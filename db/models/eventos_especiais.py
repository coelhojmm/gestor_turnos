# models/eventos_especiais.py

"""
Modelo para registo de eventos especiais automáticos ou manuais (ex.: feriados, férias agendadas,
baixas médicas). Estes eventos serão lidos automaticamente e usados para preencher a grelha semanal/mensal.
"""

from datetime import date
from typing import Optional
from sqlmodel import SQLModel, Field

class EventoEspecial(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    data: date = Field(index=True)
    nome: str  # Ex.: "Feriado Nacional", "Férias - Paula", "Baixa Médica"
    tipo: str  # Ex.: "FERIADO", "FERIAS", "BAIXA"
    colaborador_id: Optional[int] = Field(default=None, foreign_key="employee.id")  # Nulo se for feriado

    # Campos extra para controlo
    observacoes: Optional[str] = None
    origem: Optional[str] = None  # Ex.: "Automático", "Manual"

    
# Este modelo deve ser carregado com feriados nacionais automaticamente.
# Férias e baixas poderão ser carregadas manualmente pelo utilizador.
# Exemplo de uso: ao carregar a grelha semanal, verificar se existe evento especial nesse dia e colaborador.
