# pages/resumo_colaborador.py

import streamlit as st
from datetime import date
from sqlmodel import select
from sqlmodel import Session
from sqlalchemy.orm import selectinload

from db.database import get_session
from db.models_definitions import CalendarEvent, Employee, ShiftTemplate
from utils.datas import datas_da_semana

# -------------------------
# Cabeçalho
# -------------------------
st.set_page_config(page_title="Resumo por Colaborador")
st.title("Resumo Semanal por Colaborador")

# -------------------------
# Datas e semana
# -------------------------
data_base = st.date_input("Escolher uma data da semana:", value=date.today())
datas_semana = datas_da_semana(data_base)
st.write(f"Semana selecionada: {datas_semana[0]} a {datas_semana[-1]}")

# -------------------------
# Sessão e dados
# -------------------------
session = get_session()
colaboradores = session.exec(select(Employee).order_by(Employee.name)).all()
eventos = session.exec(
    select(CalendarEvent)
    .where(CalendarEvent.event_date.in_(datas_semana))
    .options(selectinload(CalendarEvent.shift_template), selectinload(CalendarEvent.employee))
).all()

# -------------------------
# Agrupar eventos por colaborador
# -------------------------
resumo = {}
for ev in eventos:
    nome = ev.employee.name if ev.employee else "(Desconhecido)"
    if nome not in resumo:
        resumo[nome] = []
    resumo[nome].append(ev)

# -------------------------
# Mostrar resultados
# -------------------------
for nome in sorted(resumo):
    st.subheader(nome)
    for ev in sorted(resumo[nome], key=lambda x: x.event_date):
        st.write(f"{ev.event_date}: {ev.event_type} - {ev.shift_template.code_display if ev.shift_template else ''}  ")
