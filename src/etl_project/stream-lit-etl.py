from etl_project.conection import conexao
import streamlit as stl
import pandas as pd
import time
import plotly.express as px
import os
from dotenv import load_dotenv

load_dotenv()

@stl.cache_data(ttl=1) # Fica em cache por 1 minutos
def extractToGrafic():
    tabela = os.getenv('DB_TABLE')
    engine = conexao()

    df = pd.read_sql(f"SELECT * FROM {tabela}", engine)
    df.rename(columns={'crypto': 'Ticker', 'amount': 'Cotação em Dolar', 'amount_brl': 'Cotação em Real', 'timestamp':'Data e Hora', 'id': 'ID'}, inplace=True)
    df['Data e Hora'] = pd.to_datetime(df['Data e Hora']).dt.strftime('%d/%m/%y %H:%M:%S')

    return df


dados = extractToGrafic()

# --- Configuração da Página ---
stl.set_page_config(
    page_title="ETL - Coinbase",
    page_icon="💰",
    layout="centered"
)
#

# -- Título e Descrição ---
stl.title("💵 Cotação do Bitcoin")
stl.caption("Nós lhe mostramos a cotação do Bitcoin em Dolar e em Real, basta selecionar abaixo.")
stl.divider()
#

# -- Widgets de Entrada ---
op = ["Dolar", "Real"]
selecao = stl.selectbox("Escolha entre: Dolar e Real", op, index=None, placeholder="Selecione uma moeda", help="Selecione ou digite apenas Dolar ou Real")
#

# timeStamp = dados['Data e Hora']
# cotacaoReal = dados['Cotação em Real']
# cotacaoDolar = dados['Cotação em Dolar']


if selecao == None:
    stl.info("Selecione uma opção acima")
    
elif selecao == "Dolar":
    stl.line_chart(dados, x="Data e Hora", y="Cotação em Dolar", color="#FF8C00")
    stl.caption(f"Última atualização: {pd.Timestamp.now().strftime('%H:%M:%S')}")
    
else:
    stl.line_chart(dados, x="Data e Hora", y="Cotação em Real")
    stl.caption(f"Última atualização: {pd.Timestamp.now().strftime('%H:%M:%S')}")


# time.sleep(5)
# stl.rerun()
