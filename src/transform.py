import logging
import pandas as pd

#configura o logger do módulo
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

def transform_sensors(location_id, location_name, sensors_data):
    # transforma o JSON bruto da API em um DataFrame organizado
    rows = []
    for sensor in sensors_data.get("results", []):
        latest = sensor.get("latest", {})
        summary = sensor.get("summary", {})
        parameter = sensor.get("parameter", {})
        row = {
            "location_id": location_id,
            "location_name": location_name,
            "sensor_id": sensor.get("id"),
            "parameter": parameter.get("name"),
            "unit": parameter.get("units"),
            "latest_value": latest.get("value"),
            "latest_datetime": latest.get("datetime", {}).get("local"),
            "avg": summary.get("avg"),
            "min": summary.get("min"),
            "max": summary.get("max"),
        }
        rows.append(row)

    df = pd.DataFrame(rows)
    # remove linhas duplicadas baseado no sensor_id
    df = df.drop_duplicates(subset=["sensor_id"])
    logger.info(f"{len(df)} sensores transformados para a estação {location_name}")
    return df