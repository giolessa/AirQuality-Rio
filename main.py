import logging
from src.extract import fetch_locations, fetch_measurements
from src.transform import transform_sensors
from src.load import load_dataframe

# configura o logger principal
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

def run():
    # busca todas as estações do rio
    logger.info("Buscando estações do Rio de Janeiro...")
    data = fetch_locations()
    estacoes = data.get("results", [])
    logger.info(f"{len(estacoes)} estações encontradas")

    # para cada estação, busca os sensores, transforma e salva
    for estacao in estacoes:
        location_id = estacao.get("id")
        location_name = estacao.get("name")
        logger.info(f"Processando estação: {location_name}")
        sensores = fetch_measurements(location_id)
        df = transform_sensors(location_id, location_name, sensores)
        load_dataframe(df)

if __name__ == "__main__":
    run()