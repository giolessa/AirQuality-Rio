import os
import requests
import logging
from dotenv import load_dotenv

load_dotenv()

#configura logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

#le as variaveis de ambiente do env
BASE_URL = os.getenv("OPENAQ_BASE_URL")
CITY = os.getenv("OPENAQ_CITY")
API_KEY = os.getenv("OPENAQ_API_KEY")

def fetch_locations():

    logger.info("Buscando estações")
    #busca estacoes de medicao filtrando pelo brasil 
    url = f"{BASE_URL}/locations"

    params = {
        "iso": "BR",
        "limit": 100
    }
    headers = {
        "X-API-Key": API_KEY
    }
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    
    all_data = response.json()
    #filtra apenas a estacoes. da cidade. configurada(rj) no .env
    filtered_results = []
    
    for location in all_data.get("results", []):

        locality = str(location.get("locality", "")).strip().lower()
        name = str(location.get("name", "")).strip().lower()
        target_city = CITY.strip().lower()
        
        if target_city in locality or target_city in name:
            filtered_results.append(location)

    logger.info(f"Encontradas {len(filtered_results)} estações na cidade {CITY}")    
    all_data["results"] = filtered_results
    return all_data

def fetch_measurements(location_id):
    #busca os sensores e leituras de uma estacao pelo id 
    url = f"{BASE_URL}/locations/{location_id}/sensors"

    headers = {
        "X-API-Key": API_KEY
    }

    logger.info(f"Buscando sensores da estação {location_id}")
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    return response.json()

if __name__ == "__main__":

    from src.transform import transform_sensors

    data = fetch_locations()
    results = data.get("results", [])

    print(f"Sucesso! Encontradas {len(results)} estações no {CITY}:\n")

    for estacao in results:

        print(f"ID: {estacao.get('id')} | Nome: {estacao.get('name')} | Localidade: {estacao.get('locality')}")

    primeira = results[0]

    print(f"\nBuscando sensores da estação: {primeira.get('name')}")

    sensores = fetch_measurements(primeira.get("id"))
    df_sensores = transform_sensors(primeira.get("id"), primeira.get("name"), sensores)
    print(df_sensores)