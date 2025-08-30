
# -----------------------------------------
# Ficheiro: pages/atribuir_eventos.py
# Função: Permite atribuir manualmente turnos e eventos aos colaboradores.
# Interface simples com opções de filtro e formulário para criar eventos.
# -----------------------------------------

import streamlit as st
from datetime import datetime, date
from sqlmodel import Session, select
from db.database import engine
from db.models_definitions import CalendarEvent, Employee, ShiftTemplate, EventType
from config.config_turnos_essenciais import turnos_essenciais



st.title("📝 Atribuir Turnos / Eventos")

with Session(engine) as session:
    colaboradores = session.exec(select(Employee).order_by(Employee.name)).all()
    turnos = session.exec(select(ShiftTemplate).order_by(ShiftTemplate.code_display)).all()

# Formulário de criação de evento
with st.form("form_evento"):
    colab = st.selectbox("Colaborador", colaboradores, format_func=lambda c: c.name)
    data_evento = st.date_input("Data do Evento", value=date.today())
    tipo_evento = st.selectbox("Tipo de Evento", list(EventType))
    turno = st.selectbox("Turno", turnos, format_func=lambda t: t.code_display, index=0 if turnos else None)
    horas = st.number_input("Horas", min_value=0.0, max_value=24.0, value=8.0)
    notas = st.text_area("Notas", placeholder="Observações adicionais")

    submitted = st.form_submit_button("✅ Atribuir Evento")

    if submitted:
        with Session(engine) as session:
            novo_evento = CalendarEvent(
                employee_id=colab.id,
                event_date=data_evento,
                event_type=tipo_evento,
                shift_template_id=turno.id if turno else None,
                hours=horas,
                notes=notas,
                created_at=datetime.utcnow()
            )
            session.add(novo_evento)
            session.commit()
            st.success("✅ Evento atribuído com sucesso!")
