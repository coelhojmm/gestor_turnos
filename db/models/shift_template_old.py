# db/models/shift_template.py

"""
Modelo ShiftTemplate: representa um tipo de turno padrão.
Cada turno está associado a uma Área e a um Período (manhã, tarde, etc).
Contém ainda atributos como código visível, descrição, se é sábado, e horas padrão.
Este modelo é utilizado para gerar eventos no calendário (CalendarEvent).
"""

from typing import Optional
from sqlmodel import SQLModel, Field


class ShiftTemplate(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    period_id: Optional[int] = Field(default=None, foreign_key="period.id", description="ID do período")
    area_id: Optional[int] = Field(default=None, foreign_key="area.id", description="ID da área")

    code_display: str = Field(index=True, description="Sigla do turno a mostrar na interface")
    description: Optional[str] = Field(default=None, description="Descrição detalhada do turno")

    is_saturday: Optional[bool] = Field(default=False, description="Indica se o turno é ao sábado")
    hours_default: Optional[int] = Field(default=None, description="Número de horas padrão deste turno")
