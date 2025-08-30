# utils/helpers.py
"""
Funções auxiliares reutilizáveis para a aplicação 'Gestor de Turnos'.

Inclui:
- Datas da semana atual
- Conversão de dias da semana
- Atualização de eventos na base de dados
"""

from datetime import date, timedelta
from sqlmodel import Session
from db.database import engine
from db.models_definitions import CalendarEvent
from datetime import date, timedelta

def get_current_week_dates(start_on_monday: bool = True) -> list[date]:
    """
    Retorna uma lista com as datas da semana atual.
    Por padrão, começa na segunda-feira.
    """
    today = date.today()
    weekday = today.weekday() if start_on_monday else (today.weekday() + 1) % 7
    start_of_week = today - timedelta(days=weekday)
    return [start_of_week + timedelta(days=i) for i in range(7)]

def get_week_start_from_date(d: date) -> date:
    """
    Retorna a data da segunda-feira da semana que contém a data d.
    """
    return d - timedelta(days=d.weekday())

def dia_semana_str(d: date) -> str:
    """
    Retorna o nome do dia da semana em português para uma dada data.
    """
    dias = ["Segunda", "Terça", "Quarta", "Quinta", "Sexta", "Sábado", "Domingo"]
    return dias[d.weekday()]

def atualizar_evento_na_bd(evento_id: int, campo: str, novo_valor):
    """
    Atualiza um campo específico de um evento na base de dados.

    Args:
        evento_id: ID do evento a ser atualizado.
        campo: Nome do campo a atualizar (ex: 'notes', 'hours').
        novo_valor: Novo valor a atribuir ao campo.
    """
    with Session(engine) as session:
        evento = session.get(CalendarEvent, evento_id)
        if not evento:
            raise ValueError(f"Evento com ID {evento_id} não encontrado.")

        setattr(evento, campo, novo_valor)
        session.add(evento)
        session.commit()



def get_week_range(reference_date: date):
    """
    Devolve uma tupla (start_date, end_date) correspondente à semana da data de referência.
    Início = segunda-feira, fim = domingo.
    """
    weekday = reference_date.weekday()  # 0=segunda, 6=domingo
    start_date = reference_date - timedelta(days=weekday)
    end_date = start_date + timedelta(days=6)
    return start_date, end_date
