# pages/week_summary.py

import streamlit as st
from datetime import date
from sqlmodel import Session, select
from db.database import engine
from db.models_definitions import Employee, CalendarEvent
from utils.datas import datas_da_semana
from utils.tabelas import construir_tabela_resumo_semana
from utils.graficos import grafico_barras_turnos

# ---------------------
# Cabeçalho
# ---------------------
st.title("Resumo Semanal de Turnos")
st.write("Este painel mostra um resumo dos turnos atribuídos por colaborador para a semana selecionada.")

# ---------------------
# Datas da semana
# ---------------------
data_ref = st.date_input("Escolha uma data da semana", value=date.today())
datas_semana = datas_da_semana(data_ref)
st.write(f"Semana de {datas_semana[0].strftime('%d/%m/%Y')} a {datas_semana[-1].strftime('%d/%m/%Y')}")

# ---------------------
# Carregar dados
# ---------------------
with Session(engine) as session:
    eventos = session.exec(
        select(CalendarEvent).where(CalendarEvent.event_date.in_(datas_semana))
    ).all()
    colaboradores = session.exec(select(Employee)).all()

# ---------------------
# Construir tabela resumo
# ---------------------
with Session(engine) as session:
    tabela_resumo = construir_tabela_resumo_semana(session, datas_semana)
st.dataframe(tabela_resumo, use_container_width=True)

# ---------------------
# Gráfico de barras
# ---------------------
st.subheader("Distribuição de Turnos por Colaborador")
st.pyplot(grafico_barras_turnos(tabela_resumo))
