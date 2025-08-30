# logic/validacao_turnos.py
"""
Validação de turnos essenciais e eventos atribuídos.
"""

from typing import List
from sqlmodel import Session, select
from db.models_definitions import ShiftTemplate


def obter_turnos_essenciais(session: Session) -> set[str]:
    """
    Obtém todas as siglas de turnos essenciais a partir da base de dados.
    Por padrão, considera todos os turnos como essenciais.
    """
    turnos = session.exec(select(ShiftTemplate)).all()
    return set(t.code_display for t in turnos)


def verificar_turnos_essenciais(eventos_simplificados: List[dict], turnos_essenciais: set[str]) -> List[str]:
    """
    Verifica se todos os turnos essenciais estão presentes nos eventos da semana.
    """
    atribuídos = set(e["sigla"] for e in eventos_simplificados if e["sigla"] in turnos_essenciais)
    faltam = turnos_essenciais - atribuídos
    return sorted(list(faltam))


def turnos_essenciais_alerta(faltam: List[str]) -> List[str]:
    """
    Gera mensagens de alerta formatadas para cada turno essencial em falta.
    """
    return [f"⚠️ Turno essencial em falta: {sigla}" for sigla in faltam]
