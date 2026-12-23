from sqlalchemy import (
    create_engine,
    Table, Column, MetaData,
    Integer, String, Float, DateTime
)
import os
from dotenv import load_dotenv


load_dotenv()

def conexao():

# Criando a conexão com o Banco de Dados MySQL
    host = os.getenv('DB_HOST')
    name_db = os.getenv('DB_NAME')
    user = os.getenv('DB_USER')
    port = os.getenv('DB_PORT')
    password = os.getenv('DB_PASSWORD')


    return create_engine(
        f"mysql+pymysql://{user}:{password}@{host}:{port}/{name_db}"
    )

def criar_tabela(engine):
    metadata = MetaData()
    tabela = os.getenv('DB_TABLE')

    Table(
        tabela, metadata,
        Column("id",              Integer,    primary_key=True, autoincrement=True),
        Column("crypto",          String(50), nullable=False),
        Column("amount",          Float,      nullable=False),
        Column("cotacao_usd_brl", Float,      nullable=False),
        Column("amount_brl",      Float,      nullable=False),
        Column("timestamp",       DateTime),
    )
 
    metadata.create_all(engine, checkfirst=True)
