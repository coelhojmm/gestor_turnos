# pages/global_view.py

import streamlit as st
from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession
from sqlalchemy.orm import selectinload
from datetime import date, timedelta

from db.database import get_session
from db.models_definitions import CalendarEvent, Employee, ShiftTemplate

from utils.datas import datas_da_semana
from ui.components import mostrar_tabela_eventos

st.set_page_config(page_title="Visão Global da Semana", layout="wide")
st.title("🔍 Visão Global da Semana")

# ---------------------
# Datas da semana selecionada
# ---------------------
data_base = st.date_input("Escolha uma data da semana", value=date.today())
datas_semana = datas_da_semana(data_base)
st.markdown(f"### Semana de {datas_semana[0].strftime('%d/%m/%Y')} a {datas_semana[-1].strftime('%d/%m/%Y')}")

# ---------------------
# Carregar eventos com shift_template e employee
# ---------------------
session = get_session()
with session as s:
    eventos = s.exec(
        select(CalendarEvent)
        .options(
            selectinload(CalendarEvent.shift_template).selectinload(ShiftTemplate.area),
            selectinload(CalendarEvent.employee)
        )
        .where(CalendarEvent.event_date.in_(datas_semana))
    ).all()

# ---------------------
# Mostrar tabela
# ---------------------
mostrar_tabela_eventos(eventos)
