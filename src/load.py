import os 
from sqlalchemy import create_engine
import logging
from dotenv import load_dotenv

load_dotenv()

#configuracao do logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

#Aqui ocorre a leitura das variáveis de conexao do .env
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")  
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")  

def get_engine():
    #monta a string de conexao e cria o engino do. sqlalchemy
    url = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    return create_engine(url)

def load_dataframe(df, table_name="sensors"):
    
    engine = get_engine()
    #salva o dataframe no banco

    df.to_sql(table_name, engine, if_exists="append", index=False)
    logger.info(f"{len(df)} registros inseridos na tabela {table_name}")