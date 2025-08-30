# pages/dashboard.py

from datetime import date
import streamlit as st
from sqlmodel import Session, select
from sqlalchemy.orm import selectinload

from db.database import get_session
from db.models_definitions import CalendarEvent, Employee  # Garantir import da relação
from utils.dates import get_month_range
from utils.datas import datas_da_semana
from ui.components import mostrar_tabela_eventos


# Forçar carregamento da tabela para evitar erro no selectinload
CalendarEvent.__table__

# Configuração da página
st.set_page_config(page_title="Dashboard Mensal", layout="wide")
st.title("✨ Dashboard - Turnos do Mês")

# Obter sessão da base de dados
session: Session = get_session()

# Data de referência atual
data_referencia = date.today()

# Obter o intervalo do mês atual
data_inicio, data_fim = get_month_range(data_referencia)

# Consulta dos eventos com pré-carregamento das relações
eventos = session.exec(
    select(CalendarEvent)
    .where(CalendarEvent.event_date.between(data_inicio, data_fim))
    .options(
        selectinload(CalendarEvent.employee),
        selectinload(CalendarEvent.shift_template)
    )
).all()

# Mostrar a tabela de eventos
mostrar_tabela_eventos(eventos, titulo="Turnos e eventos no mês")
