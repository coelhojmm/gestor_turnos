# app/week_editable.py

from datetime import date
from sqlmodel import select
from sqlalchemy.orm import selectinload
from db.database import get_session
from db.models_definitions import CalendarEvent

def carregar_eventos_para_semana(datas_semana):
    with get_session() as session:
        eventos = session.exec(
            select(CalendarEvent)
            .where(CalendarEvent.event_date.in_(datas_semana))
            .options(selectinload(CalendarEvent.shift_template))
        ).all()
        return eventos

def atualizar_evento(evento_id: int, novo_tipo: str = None, nova_sigla: str = None, novo_texto: str = None):
    from db.models import EventType, ShiftTemplate

    with get_session() as session:
        evento = session.get(CalendarEvent, evento_id)
        if not evento:
            return f"❌ Evento com ID {evento_id} não encontrado."

        if novo_tipo and novo_tipo != "SHIFT":
            evento.event_type = EventType(novo_tipo)
            evento.shift_template_id = None
        elif nova_sigla:
            turno = session.exec(select(ShiftTemplate).where(ShiftTemplate.code_display == nova_sigla)).first()
            if turno:
                evento.shift_template_id = turno.id
                evento.event_type = EventType.SHIFT
            else:
                return f"⚠️ Turno com sigla '{nova_sigla}' não encontrado."

        if novo_texto is not None:
            evento.notes = novo_texto

        session.add(evento)
        session.commit()
        return f"✅ Evento {evento_id} atualizado com sucesso."

def apagar_evento(evento_id: int):
    with get_session() as session:
        evento = session.get(CalendarEvent, evento_id)
        if not evento:
            return f"❌ Evento com ID {evento_id} não encontrado."

        session.delete(evento)
        session.commit()
        return f"🗑️ Evento {evento_id} apagado com sucesso."

def criar_evento(data: date, nome_colab: str, sigla: str, texto: str = None):
    from db.models import Employee, ShiftTemplate, EventType

    with get_session() as session:
        colaborador = session.exec(select(Employee).where(Employee.name == nome_colab)).first()
        if not colaborador:
            return f"❌ Colaborador '{nome_colab}' não encontrado."

        turno = session.exec(select(ShiftTemplate).where(ShiftTemplate.code_display == sigla)).first()
        if not turno:
            return f"❌ Turno '{sigla}' não encontrado."

        evento = CalendarEvent(
            employee_id=colaborador.id,
            event_date=data,
            event_type=EventType.SHIFT,
            shift_template_id=turno.id,
            notes=texto
        )
        session.add(evento)
        session.commit()
        return f"✅ Evento criado para {nome_colab} em {data.strftime('%d-%m-%Y')} com turno {sigla}."
