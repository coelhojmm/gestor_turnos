# scripts/seed_calendar_events.py

"""
Este script serve para criar eventos manuais na base de dados.
Pode ser utilizado para inserir férias, folgas ou turnos já definidos de exemplo.
"""

from sqlmodel import Session
from db.database import engine
from db.models_definitions import CalendarEvent, EventType
from datetime import date
from sqlalchemy import select

# --------------------------
# Eventos manuais de exemplo
# --------------------------
eventos = [
    CalendarEvent(
        employee_id=1,
        event_date=date(2025, 8, 12),
        event_type=EventType.FERIAS,
        notes="Férias agendadas previamente"
    ),
    CalendarEvent(
        employee_id=2,
        event_date=date(2025, 8, 13),
        event_type=EventType.FOLGA,
        notes="Folga semanal programada"
    ),
    CalendarEvent(
        employee_id=3,
        event_date=date(2025, 8, 14),
        event_type=EventType.BAIXA,
        notes="Baixa médica por doença"
    ),
    CalendarEvent(
        employee_id=4,
        event_date=date(2025, 8, 14),
        event_type=EventType.LICENCA,
        notes="Dias de licença: maternidade; luto; apoio à familia"
    ),
     CalendarEvent(
        employee_id=5,
        event_date=date(2025, 8, 15),
        event_type=EventType.FERIAS_A,
        notes="Férias agendadas previamente do ano anterior"
    ),
       CalendarEvent(
        employee_id=6,
        event_date=date(2025, 8, 15),
        event_type=EventType.FERIAS_B,
        notes="Férias agendadas previamente para o ano seguinte"
    ),
     CalendarEvent(
        employee_id=7,
        event_date=date(2025, 8, 15),
        event_type=EventType.FORMACAO_EXT,
        notes="Formação Externa - Curso de especialização; Congressos"
    ),   
    CalendarEvent(
        employee_id=8,
        event_date=date(2025, 8, 15),
        event_type=EventType.OUTRO,
        notes="Ausência por motivos pessoais"
    ),
]

# --------------------------
# Inserção na base de dados
# --------------------------
with Session(engine) as session:
    for ev in eventos:
        session.add(ev)
        print(f"✅ Evento adicionado: {ev.event_type} para colaborador {ev.employee_id} em {ev.event_date}")
    evento = session.exec(select(CalendarEvent)).first()
    print(evento.shift_template)  # Deve funcionar se o relacionamento existir
    session.commit()

print("✔️ Eventos manuais inseridos com sucesso.")
