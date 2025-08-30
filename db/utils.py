# db/utils.py

"""
Funções auxiliares comuns para uso em scripts e dashboards do projeto 'gestor_turnos'.
Inclui utilitários para formatação de datas, consulta rápida à base de dados e outras tarefas.
"""

from sqlmodel import Session, select
from db.database import engine
from db.models_definitions import Employee, Area, Period, ShiftTemplate, CalendarEvent
from datetime import date, timedelta
import pandas as pd

# ---------------------------
# 🔍 Consulta de entidades simples
# ---------------------------

def get_all_employees():
    """Devolve todos os colaboradores ativos ordenados por nome."""
    with Session(engine) as session:
        return session.exec(select(Employee).where(Employee.active == True).order_by(Employee.name)).all()

def get_all_areas():
    """Devolve todas as áreas ordenadas por código."""
    with Session(engine) as session:
        return session.exec(select(Area).order_by(Area.code)).all()

def get_all_periods():
    """Devolve todos os períodos ordenados por código."""
    with Session(engine) as session:
        return session.exec(select(Period).order_by(Period.code)).all()

def get_all_shift_templates():
    """Devolve todos os templates de turno disponíveis."""
    with Session(engine) as session:
        return session.exec(select(ShiftTemplate).order_by(ShiftTemplate.code_display)).all()

# ---------------------------
# 📅 Utilitários de datas
# ---------------------------

def get_week_dates(reference_date: date) -> list[date]:
    """
    Dada uma data, devolve a lista de datas (segunda a domingo) correspondentes à semana dessa data.
    """
    weekday = reference_date.weekday()
    monday = reference_date - timedelta(days=weekday)
    return [monday + timedelta(days=i) for i in range(7)]

# ---------------------------
# 🧪 Exemplo de função utilitária
# ---------------------------

def format_name(name: str) -> str:
    """Formata o nome com primeira letra maiúscula e restantes minúsculas."""
    return ' '.join([word.capitalize() for word in name.strip().split()])

# ---------------------------
# 📊 Obtenção de eventos com dados ligados
# ---------------------------

def get_event_data():
    """
    Obtém todos os eventos do calendário com dados dos colaboradores e turnos associados.
    Retorna um DataFrame com colunas úteis para análises e visualizações.
    """
    with Session(engine) as session:
        query = (
            select(
                CalendarEvent.id,
                CalendarEvent.event_date,
                CalendarEvent.event_type,
                CalendarEvent.hours,
                Employee.name.label("employee_name"),
                ShiftTemplate.code_display.label("shift_code"),
                ShiftTemplate.description.label("shift_description"),
            )
            .join(Employee, Employee.id == CalendarEvent.employee_id)
            .join(ShiftTemplate, ShiftTemplate.id == CalendarEvent.shift_template_id, isouter=True)
        )

        result = session.exec(query).all()

    df = pd.DataFrame(result, columns=[
        "id", "event_date", "event_type", "hours",
        "employee_name", "shift_code", "shift_description"
    ])
    return df

