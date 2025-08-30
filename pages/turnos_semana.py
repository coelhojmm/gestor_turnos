# pages/turnos_semana.py

import streamlit as st
from datetime import date, timedelta
from db.database import get_session
from utils.helpers import get_week_range
from services.tabela_turnos import construir_tabela_turnos
from services.gravar_turnos import gravar_turnos

st.set_page_config(page_title="Turnos da Semana", layout="wide")
st.title("✅ Gestor de Turnos - Semana")

# -----------------------------
# 1. Escolher semana
# -----------------------------
col1, col2 = st.columns(2)
with col1:
    data_escolhida = st.date_input("Escolhe uma data da semana", value=date.today())

data_inicio, data_fim = get_week_range(data_escolhida)
datas_semana = [data_inicio + timedelta(days=i) for i in range(7)]

st.markdown(f"### Semana: {data_inicio.strftime('%d/%m/%Y')} → {data_fim.strftime('%d/%m/%Y')}")

# -----------------------------
# 2. Obter dados da BD
# -----------------------------
session = get_session()
tabela_editada, turnos_disponiveis, eventos_existentes, colaboradores = construir_tabela_turnos(datas_semana, session)

# -----------------------------
# 3. Mostrar tabela para edição
# -----------------------------
st.markdown("#### ✏️ Editar Turnos da Semana")
st.dataframe(tabela_editada, use_container_width=True, hide_index=True)

# -----------------------------
# 4. Gravar alterações
# -----------------------------
if st.button("Gravar alterações", use_container_width=True):
    with st.spinner("A gravar os turnos na base de dados..."):
        gravar_turnos(tabela_editada, datas_semana, colaboradores, turnos_disponiveis, eventos_existentes, session)
        st.success("Turnos atualizados com sucesso!")
