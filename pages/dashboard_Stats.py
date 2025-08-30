# 4_Dashboard_Stats.py

"""
Dashboard de Estatísticas do Gestor de Turnos
Apresenta visualizações gráficas e métricas analíticas sobre os eventos registados:
- Total de horas por colaborador
- Distribuição de eventos por tipo
- Turnos por dia da semana
- Ausências (férias, folgas, baixas)

Requisitos:
- streamlit
- pandas
- plotly
"""
from datetime import date
import streamlit as st
import pandas as pd
import plotly.express as px
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from db.utils import get_event_data  # função que obtém todos os eventos em dataframe

st.set_page_config(page_title="Dashboards", layout="wide")
st.title("📊 Estatísticas & Dashboards")





# ----------------------------
# Filtros iniciais
# ----------------------------
df = get_event_data()
df['event_date'] = pd.to_datetime(df['event_date'])  # 🔧 força tipo correto


if df.empty:
    st.warning("Ainda não existem dados suficientes para gerar estatísticas.")
    st.stop()

col1, col2 = st.columns(2)

# Filtro por datas
min_date = pd.to_datetime(df['event_date'].min())
max_date = pd.to_datetime(df['event_date'].max())

with col1:
    date_range = st.date_input("Período a analisar", [min_date, max_date], key="filtro_datas_dashboard")


# Filtro por colaborador
with col2:
    employee_filter = st.multiselect("Colaboradores", options=df['employee_name'].unique().tolist())

# Garante que as datas estão em formato Timestamp
start_date = pd.to_datetime(date_range[0])
end_date = pd.to_datetime(date_range[1])


# Aplicar filtros
df_filtered = df.copy()
if len(date_range) == 2:
    df_filtered = df_filtered[
    (df_filtered['event_date'] >= start_date) &
    (df_filtered['event_date'] <= end_date)
]

if employee_filter:
    df_filtered = df_filtered[df_filtered['employee_name'].isin(employee_filter)]

# ----------------------------
# Estatísticas principais
# ----------------------------
st.subheader("🔢 Estatísticas Gerais")
total_eventos = len(df_filtered)
total_horas = df_filtered['hours'].sum()
total_colaboradores = df_filtered['employee_name'].nunique()
tipos_eventos = df_filtered['event_type'].nunique()

col1, col2, col3, col4 = st.columns(4)
col1.metric("Eventos Registados", total_eventos)
col2.metric("Horas Totais", f"{total_horas:.1f} h")
col3.metric("Colaboradores", total_colaboradores)
col4.metric("Tipos de Evento", tipos_eventos)

# ----------------------------
# Gráfico 1: Horas por colaborador
# ----------------------------
st.subheader("👤 Horas por Colaborador")
agg1 = df_filtered.groupby("employee_name")["hours"].sum().reset_index().sort_values(by="hours", ascending=False)
fig1 = px.bar(agg1, x="employee_name", y="hours", text_auto=True, labels={"hours": "Horas"}, title="Total de Horas por Colaborador")
st.plotly_chart(fig1, use_container_width=True)

# ----------------------------
# Gráfico 2: Distribuição de Tipos de Evento
# ----------------------------
st.subheader("📂 Tipos de Evento")
agg2 = df_filtered["event_type"].value_counts().reset_index()
agg2.columns = ["event_type", "count"]
fig2 = px.pie(agg2, values="count", names="event_type", title="Distribuição dos Tipos de Evento", hole=0.4)
st.plotly_chart(fig2, use_container_width=True)

# ----------------------------
# Gráfico 3: Turnos por Dia da Semana
# ----------------------------
st.subheader("📅 Distribuição por Dia da Semana")
df_filtered["weekday"] = pd.to_datetime(df_filtered["event_date"]).dt.day_name()
agg3 = df_filtered["weekday"].value_counts().reindex([
    "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"
], fill_value=0).reset_index()
agg3.columns = ["weekday", "count"]
fig3 = px.bar(agg3, x="weekday", y="count", text_auto=True, title="Eventos por Dia da Semana")
st.plotly_chart(fig3, use_container_width=True)

# ----------------------------
# Tabela complementar (opcional)
# ----------------------------
st.subheader("📋 Tabela de Eventos (filtros aplicados)")
st.dataframe(df_filtered.sort_values("event_date"), use_container_width=True)
