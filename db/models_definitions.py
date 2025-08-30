from enum import Enum
from datetime import date, datetime
from typing import Optional
from sqlmodel import SQLModel, Field, Relationship

# -----------------------------
# ENUM de Tipos de Evento
# -----------------------------
class EventType(str, Enum):
    SHIFT = "SHIFT"
    FOLGA = "FOLGA"
    FERIAS = "FERIAS"
    FERIAS_A = "FERIAS_A"
    FERIAS_B = "FERIAS_B"
    ANIV = "ANIVERSARIO"
    ANIV_F = "ANIVERSARIO_FILHOS"
    BAIXA = "BAIXA MEDICA"
    LICENCA = "LICENCA"
    FORMACAO_EXT = "FORMACAO EXTERNA"
    OUTRO = "OUTRO"

# -----------------------------
# MODELOS
# -----------------------------
class Employee(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(index=True, unique=True)
    active: bool = Field(default=True)
    start_date: Optional[date] = None
    weekly_hours: Optional[int] = None
    role: Optional[str] = None

    events: list["CalendarEvent"] = Relationship(
        back_populates="employee",
        sa_relationship_kwargs={
            "cascade": "all, delete-orphan",
            "lazy": "selectin",
        },
    )

class Area(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    code: str = Field(index=True, unique=True)
    name: str
    color_hex: Optional[str] = Field(default="#cccccc")

    shift_templates: list["ShiftTemplate"] = Relationship(
        back_populates="area",
        sa_relationship_kwargs={
            "cascade": "all, delete-orphan",
            "lazy": "selectin",
        },
    )

class Period(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    code: str = Field(index=True, unique=True)
    name: str
    start_time: Optional[str] = None
    end_time: Optional[str] = None

    shift_templates: list["ShiftTemplate"] = Relationship(
        back_populates="period",
        sa_relationship_kwargs={
            "cascade": "all, delete-orphan",
            "lazy": "selectin",
        },
    )

class ShiftTemplate(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    period_id: Optional[int] = Field(default=None, foreign_key="period.id")
    area_id: Optional[int] = Field(default=None, foreign_key="area.id")
    code_display: str = Field(index=True, unique=True)
    description: Optional[str] = None
    is_saturday: Optional[bool] = False
    hours_default: Optional[int] = None

    period: Optional["Period"] = Relationship(
        back_populates="shift_templates",
        sa_relationship_kwargs={"lazy": "selectin"},
    )
    area: Optional["Area"] = Relationship(
        back_populates="shift_templates",
        sa_relationship_kwargs={"lazy": "selectin"},
    )
    calendar_events: list["CalendarEvent"] = Relationship(
        back_populates="shift_template",
        sa_relationship_kwargs={"lazy": "selectin"},
    )

class CalendarEvent(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    employee_id: int = Field(foreign_key="employee.id", index=True)
    event_date: date = Field(index=True)
    event_type: EventType = Field(nullable=False)
    shift_template_id: Optional[int] = Field(default=None, foreign_key="shifttemplate.id")
    hours: Optional[float] = None
    notes: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)

    employee: Optional["Employee"] = Relationship(
        back_populates="events",
        sa_relationship_kwargs={"lazy": "selectin"},
    )
    shift_template: Optional["ShiftTemplate"] = Relationship(
        back_populates="calendar_events",
        sa_relationship_kwargs={"lazy": "selectin"},
    )
