# scripts/seed_areas_periods.py

"""
Este script inicializa (sementeia) a base de dados com dados
básicos obrigatórios para funcionamento do sistema: áreas e períodos.
Deve ser executado depois da criação da base de dados.
"""

import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from sqlmodel import Session
from db.database import engine
from db.models_definitions import Area, Period

# ----------------------
# Dados de exemplo (personalizáveis)
# ----------------------
areas = [
    {"code": "L1", "name": "Linha 1", "color_hex": "#FFC0CB"},
    {"code": "L2", "name": "Linha 2", "color_hex": "#F57B8F"},
    {"code": "L3", "name": "Linha 3", "color_hex": "#F0526C"},
    {"code": "Hem", "name": "Hematologia", "color_hex": "#87CEEB"},
    {"code": "Ur", "name": "Urinas", "color_hex": "#90EE90"},
    {"code": "Al", "name": "Alergologia", "color_hex": "#E0764C"},
    {"code": "Pre", "name": "Preanalítico", "color_hex": "#D3D3D3"},
    {"code": "El", "name": "Eletroforeses", "color_hex": "#ADD8E6"},
    {"code": "Stocks", "name": "Stocks", "color_hex": "#F5DEB3"},
    {"code": "AEQ", "name": "Avaliação da Qualidade", "color_hex": "#C68F29"},
    {"code": "Apoio", "name": "Apoio", "color_hex": "#45B083"},
    {"code": "FI", "name": "Formação Interna", "color_hex": "#717CC6"}
]

periods = [
    {"code": "M", "name": "Manhã", "start_time": "08:00", "end_time": "16:00"},
    {"code": "T", "name": "Tarde", "start_time": "16:00", "end_time": "24:00"},
    {"code": "I", "name": "Intermédio", "start_time": "10:00", "end_time": "18:00"}
]

# ----------------------
# Inserção na base de dados
# ----------------------

with Session(engine) as session:
    for a in areas:
        area = Area(**a)
        session.add(area)

    for p in periods:
        period = Period(**p)
        session.add(period)

    session.commit()

print("✅ Áreas e Períodos adicionados com sucesso à base de dados.")
