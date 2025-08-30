# pages/visao_mensal.py

import streamlit as st
from datetime import date, timedelta
from sqlmodel import select
from sqlalchemy.orm import selectinload
from db.database import get_session
from db.models_definitions import CalendarEvent, Employee, ShiftTemplate

# ------------------------------
# Função para obter eventos do mês
# ------------------------------
def obter_eventos_mes(session, data_referencia):
    inicio_mes = data_referencia.replace(day=1)
    fim_mes = (inicio_mes.replace(month=inicio_mes.month % 12 + 1, day=1) - timedelta(days=1))

    statement = (
        select(CalendarEvent)
        .where(CalendarEvent.event_date.between(inicio_mes, fim_mes))
        .options(
            selectinload(CalendarEvent.employee),
            selectinload(CalendarEvent.shift_template)
        )
    )
    return session.exec(statement).all()

# ------------------------------
# UI principal
# ------------------------------
def main():
    st.title("Visão Mensal de Turnos")

    hoje = date.today()
    data_referencia = st.date_input("Escolha o mês", value=hoje, format="DD/MM/YYYY")

    with get_session() as session:
        eventos = obter_eventos_mes(session, data_referencia)

        st.subheader("Eventos encontrados")
        for ev in eventos:
            st.write(f"{ev.event_date}: {ev.employee.name} - {ev.event_type} - {ev.shift_template.code_display if ev.shift_template else 'Sem turno'}")

if __name__ == "__main__":
    main()
