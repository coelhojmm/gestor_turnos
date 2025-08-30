# services/tabela_turnos.py

from datetime import timedelta
from sqlmodel import Session, select
from sqlalchemy.orm import selectinload
from db.models_definitions import CalendarEvent, Employee, ShiftTemplate
from typing import List, Tuple

def construir_tabela_turnos(dates_week: List, session: Session) -> Tuple[List[dict], List[ShiftTemplate], List[CalendarEvent], List[Employee]]:
    """
    Constrói a tabela de turnos da semana.

    Retorna:
    - tabela_editada: Lista de dicionários com colunas [colaborador, data1, data2, ..., data7]
    - turnos: Lista de todos os ShiftTemplates
    - eventos: Lista de CalendarEvents para a semana
    - colaboradores: Lista de colaboradores
    """
    eventos = session.exec(
        select(CalendarEvent)
        .where(CalendarEvent.event_date.in_(dates_week))
        .options(selectinload(CalendarEvent.shift_template), selectinload(CalendarEvent.employee))
    ).all()

    colaboradores = session.exec(select(Employee)).all()
    turnos = session.exec(select(ShiftTemplate)).all()

    # Inicializar tabela com uma linha por colaborador
    tabela_editada = []
    for colab in colaboradores:
        linha = {"colaborador": colab.name}
        for dia in dates_week:
            linha[str(dia)] = ""

        # Preencher com eventos existentes
        for ev in eventos:
            if ev.employee_id == colab.id and ev.event_date in dates_week:
                nome_evento = ""
                if ev.event_type == "SHIFT" and ev.shift_template:
                    nome_evento = ev.shift_template.code_display
                elif ev.event_type:
                    nome_evento = ev.event_type

                linha[str(ev.event_date)] = nome_evento
        tabela_editada.append(linha)

    return tabela_editada, turnos, eventos, colaboradores
