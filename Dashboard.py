import pandas as pd
import streamlit as st
import plotly.express as px

# Carregamento dos dados
dados = pd.read_csv('dados_analisados.csv')
hora = pd.read_csv('HORA.csv')

# Configuração da página
st.set_page_config(layout='wide')
st.title('ACTIONS TELEVENDAS :chart_with_upwards_trend:')

# Função para colorir as células com base nos valores
def color_total(val):
    if val > 130:
        return 'background-color: green; color: white'
    elif val < 130:
        return 'background-color: yellow; color: black'
    else:
        return ''

# Tratamento das datas
dados['fecha_accion'] = pd.to_datetime(dados['fecha_accion'], errors='coerce')
hora['DATA'] = pd.to_datetime(hora['DATA'], errors='coerce')

# Remove linhas com data inválida
dados = dados.dropna(subset=['fecha_accion'])
hora = hora.dropna(subset=['DATA'])

# Unificar as datas disponíveis (tanto de 'fecha_accion' quanto de 'DATA')
datas_dados = dados['fecha_accion'].dt.date.unique()
datas_hora = hora['DATA'].dt.date.unique()
datas_disponiveis = sorted(set(datas_dados) | set(datas_hora), reverse=True)

# Filtro de data
data_selecionada = st.selectbox('📅 Selecione uma data:', datas_disponiveis)

# Layout com duas colunas
coluna1, coluna2 = st.columns(2)

# Coluna 1 – ACTIONS com filtro aplicado
with coluna1:
    st.header("ACTIONS :pushpin:")

    # Filtrar o DataFrame 'dados' pela data selecionada
    dados_filtrados = dados[dados['fecha_accion'].dt.date == data_selecionada]

    st.dataframe(
        dados_filtrados.style.applymap(color_total, subset=['Total']),
        use_container_width=True
    )

# Coluna 2 – CRM com filtro aplicado
with coluna2:
    st.header('CRM 💼')

    # Filtrar o DataFrame 'hora' pela data selecionada
    hora_filtrada = hora[hora['DATA'].dt.date == data_selecionada][['NOME', 'GESTIONES', 'DATA']]

    st.dataframe(
        hora_filtrada.style.applymap(color_total, subset=['GESTIONES']),
        use_container_width=True
    )
