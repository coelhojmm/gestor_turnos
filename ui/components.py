# ui/components.py

import streamlit as st
import pandas as pd
from db.models_definitions import CalendarEvent

def mostrar_tabela_eventos(eventos: list[CalendarEvent], titulo: str = None):
    """
    Mostra os eventos numa tabela formatada.
    """
    if titulo:
        st.subheader(titulo)
    if not eventos:
        st.warning("Sem eventos para mostrar.")
        return

    dados = []
    for ev in eventos:
        dados.append({
            "Colaborador": ev.employee.name if ev.employee else "–",
            "Data": ev.event_date.strftime("%Y-%m-%d"),
            "Tipo": ev.event_type.value if ev.event_type else "SHIFT",
            "Turno": ev.shift_template.code_display if ev.shift_template else "–",
            "Notas": ev.notes or ""
        })

    df = pd.DataFrame(dados)
    df = df.sort_values(by="Data")

    st.dataframe(df, use_container_width=True)
