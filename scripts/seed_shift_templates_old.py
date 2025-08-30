# scripts/seed_shift_templates.py

"""
Este script preenche a tabela ShiftTemplate com base nas siglas de turnos
presentes num ficheiro CSV (lista_siglas.csv). Cada linha contém uma sigla e
uma descrição associada. O script tenta identificar automaticamente a que
período (manhã, tarde, etc.) e a que área (Linha 1, Hematologia, etc.) cada
sigla pertence, associando os IDs correspondentes.
"""

import pandas as pd
from sqlmodel import Session, select
from db.database import engine
from db.models_definitions import Area, Period, ShiftTemplate

CSV_PATH = "scripts/lista_siglas.csv"

# Leitura do CSV
df = pd.read_csv(CSV_PATH, sep=";", encoding="utf-8")
df.columns = df.columns.str.strip().str.upper()
print("🔍 Colunas encontradas no CSV:", df.columns.tolist())

# Funções auxiliares
def obter_periodo_id(sigla: str, periodos: dict) -> int | None:
    for cod, pid in periodos.items():
        if f"{cod}-" in sigla or sigla.startswith(cod):
            return pid
    return None

def obter_area_id(sigla: str, areas: dict) -> int | None:
    for cod, aid in areas.items():
        if cod in sigla:
            return aid
    return None

# Inserção na BD
with Session(engine) as session:
    periodos = {p.code: p.id for p in session.exec(select(Period)).all()}
    areas = {a.code: a.id for a in session.exec(select(Area)).all()}

    existentes = set(t.code_display.strip().lower() for t in session.exec(select(ShiftTemplate)).all())

    adicionados = 0
    ignorados = 0
    erros = 0

    for _, row in df.iterrows():
        try:
            sigla = row["SIGLA"].strip()
            descricao = row["SIGNIFICADO"].strip()

            if sigla.lower() in existentes:
                print(f"⚠️ Já existe: {sigla}")
                ignorados += 1
                continue

            period_id = obter_periodo_id(sigla, periodos)
            area_id = obter_area_id(sigla, areas)

            turno = ShiftTemplate(
                code_display=sigla,
                description=descricao,
                period_id=period_id,
                area_id=area_id,
                is_saturday="SAB" in sigla.upper() or "SÁB" in sigla.upper()
            )
            session.add(turno)
            adicionados += 1
            print(f"✅ Adicionado: {sigla} → {descricao} (Área: {area_id}, Período: {period_id})")

        except Exception as e:
            print(f"❌ Erro na sigla '{row}': {e}")
            erros += 1

    session.commit()

print(f"\n✅ Inserção concluída. Total adicionados: {adicionados}, ignorados: {ignorados}, erros: {erros}")
