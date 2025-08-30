# pages/eventos_especiais.py

import streamlit as st
from sqlmodel import Session, select
from sqlalchemy.orm import selectinload
from db.database import engine
from db.models_definitions import CalendarEvent, Employee, EventType, ShiftTemplate
from ui.components import mostrar_tabela_eventos
from datetime import date

st.title("Eventos Especiais")

with Session(engine) as session:
    eventos_especiais = session.exec(
        select(CalendarEvent)
        .options(selectinload(CalendarEvent.employee), selectinload(CalendarEvent.shift_template))
        .where(CalendarEvent.event_type.in_([
            EventType.FERIAS,
            EventType.FERIAS_A,
            EventType.FERIAS_B,
            EventType.BAIXA,
            EventType.LICENCA,
            EventType.OUTRO,
            EventType.FORMACAO_EXT
        ]))
        .order_by(CalendarEvent.event_date)
    ).all()

    st.subheader("Lista de Eventos Especiais")
    mostrar_tabela_eventos(eventos_especiais)
