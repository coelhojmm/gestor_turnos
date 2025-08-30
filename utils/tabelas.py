# utils/tabelas.py

from datetime import date
from typing import List
import pandas as pd
from sqlmodel import Session, select
from sqlalchemy.orm import selectinload
from db.models_definitions import CalendarEvent, Employee, ShiftTemplate


def construir_tabela_resumo_semana(session: Session, datas_semana: List[date]) -> pd.DataFrame:
    """
    Constrói uma tabela (DataFrame) onde cada linha representa um colaborador
    e cada coluna representa um dia da semana, com os turnos atribuídos.
    """
    # Garantir ordenação
    datas_ordenadas = sorted(datas_semana)

    # Obter todos os colaboradores ativos
    colaboradores = session.exec(select(Employee).where(Employee.active == True)).all()
    nomes_colaboradores = [col.name for col in colaboradores]

    # Criar estrutura base da tabela
    tabela = pd.DataFrame(index=nomes_colaboradores, columns=datas_ordenadas)

    # Obter eventos com turnos associados, para a semana em questão
    eventos = session.exec(
        select(CalendarEvent)
        .where(CalendarEvent.event_date.in_(datas_ordenadas))
        .options(selectinload(CalendarEvent.shift_template), selectinload(CalendarEvent.employee))
    ).all()

    for ev in eventos:
        if not ev.shift_template or not ev.employee:
            continue
        nome = ev.employee.name
        dia = ev.event_date
        turno = ev.shift_template.code_display
        if nome in tabela.index and dia in tabela.columns:
            tabela.at[nome, dia] = turno

    return tabela
