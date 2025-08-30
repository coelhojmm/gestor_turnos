# pages/1_Colaboradores.py

"""
Página Streamlit para visualizar a lista de colaboradores.
Inclui filtros por nome, estado (ativo/inativo) e função (role).
Mostra também o total de colaboradores visíveis.
"""

import streamlit as st
from sqlmodel import Session, select
from db.database import engine
from db.models_definitions import Employee
import pandas as pd

st.title("👥 Colaboradores")

# -----------------------------
# Filtros
# -----------------------------
with st.sidebar:
    st.header("Filtros")
    nome_filtro = st.text_input("🔍 Nome contém")
    estado_filtro = st.selectbox("🟢 Estado", options=["Todos", "Ativos", "Inativos"])
    role_filtro = st.text_input("🎓 Função contém")

# -----------------------------
# Obter dados
# -----------------------------
with Session(engine) as session:
    query = select(Employee)
    
    if nome_filtro:
        query = query.where(Employee.name.ilike(f"%{nome_filtro}%"))

    if estado_filtro == "Ativos":
        query = query.where(Employee.active == True)
    elif estado_filtro == "Inativos":
        query = query.where(Employee.active == False)

    if role_filtro:
        query = query.where(Employee.role.ilike(f"%{role_filtro}%"))

    colaboradores = session.exec(query).all()

# -----------------------------
# Mostrar dados
# -----------------------------
if colaboradores:
    df = pd.DataFrame([c.dict() for c in colaboradores])
    df = df.drop(columns=["id"])  # oculta coluna id
    st.success(f"{len(df)} colaborador(es) encontrados.")
    st.dataframe(df, use_container_width=True)
else:
    st.warning("Nenhum colaborador encontrado com os filtros selecionados.")
