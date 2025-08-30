# app/app.py

"""
Interface principal da aplicação Gestor de Turnos.
Página de entrada que configura o layout e apresenta uma mensagem de boas-vindas.
"""

import streamlit as st

# ---------------------
# Configuração da página
# ---------------------
st.set_page_config(
    page_title="Gestor de Turnos",
    page_icon="📅",
    layout="wide",
)

# ---------------------
# Conteúdo inicial da aplicação
# ---------------------
st.title("📅 Gestor de Turnos")
st.markdown(
    """
    Bem-vindo ao **Gestor de Turnos**.

    Utilize o menu lateral para navegar entre as diferentes funcionalidades da aplicação.
    """
)
