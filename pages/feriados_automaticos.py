# pages/feriados_automaticos.py

import streamlit as st
from sqlmodel import select
from sqlalchemy.orm import selectinload
from db.database import get_session
from db.models_definitions import CalendarEvent, Employee, EventType
from datetime import date, timedelta

st.title("🎉 Geração Automática de Feriados")

# -----------------------------------------
# Função para gerar feriados para todos os colaboradores
# -----------------------------------------
def gerar_feriados_automaticamente(data_inicio: date, data_fim: date, tipo_evento: EventType, nota: str):
    with get_session() as session:
        colaboradores = session.exec(select(Employee)).all()

        for colaborador in colaboradores:
            # Verifica se já existe evento nesse intervalo
            eventos_existentes = session.exec(
                select(CalendarEvent)
                .where(CalendarEvent.employee_id == colaborador.id)
                .where(CalendarEvent.event_date.between(data_inicio, data_fim))
                .where(CalendarEvent.event_type == tipo_evento)
                .options(selectinload(CalendarEvent.shift_template))
            ).all()

            datas_existentes = {ev.event_date for ev in eventos_existentes}

            # Gera eventos para dias ainda não preenchidos
            for dia in range((data_fim - data_inicio).days + 1):
                data_evento = data_inicio + timedelta(days=dia)
                if data_evento.weekday() >= 5:  # ignora fim de semana
                    continue
                if data_evento in datas_existentes:
                    continue

                novo_evento = CalendarEvent(
                    employee_id=colaborador.id,
                    event_date=data_evento,
                    event_type=tipo_evento,
                    notes=nota
                )
                session.add(novo_evento)

        session.commit()
        st.success("✅ Feriados gerados com sucesso!")

# -----------------------------------------
# Interface
# -----------------------------------------
tipo_evento = st.selectbox("Tipo de evento a gerar", [
    EventType.FERIAS, EventType.FOLGA, EventType.LICENCA, EventType.OUTRO
])
data_inicio = st.date_input("Data de início", value=date.today())
data_fim = st.date_input("Data de fim", value=date.today())
nota = st.text_input("Nota para os eventos", value="Feriado gerado automaticamente")

if st.button("📅 Gerar Feriados"):
    if data_fim < data_inicio:
        st.error("❌ Data de fim não pode ser anterior à data de início.")
    else:
        gerar_feriados_automaticamente(data_inicio, data_fim, tipo_evento, nota)
