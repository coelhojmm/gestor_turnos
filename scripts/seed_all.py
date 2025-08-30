# scripts/seed_all.py
"""
Este script preenche a base de dados com dados base:
- Áreas
- Períodos (manhã, tarde, intermédio)
- Colaboradores
- Turnos (a partir de CSV)
- Eventos manuais
"""

import csv
from datetime import date
from pathlib import Path
from sqlmodel import Session, select
from db.database import engine
from db.models_definitions import Area, Period, Employee, ShiftTemplate, CalendarEvent, EventType


# ---------------------
# Sessão ativa
# ---------------------
session = Session(engine)

# ---------------------
# Áreas
# ---------------------
areas = [
    ("L1", "Linha 1"),
    ("L2", "Linha 2"),
    ("L3", "Linha 3"),
    ("Al", "Alergologia"),
    ("El", "Eletroforeses"),
    ("Hem", "Hematologia"),
    ("Ur", "Urinas"),
    ("Pre", "Preanalítico"),
    ("AEQ", "Avaliação Externa da Qualidade"),
    ("Apoio", "Outras tarefas de apoio"),
    ("FI", "Formação Interna"),
    ("Stocks", "Gestão de Stocks")
]

for code, name in areas:
    if not session.exec(select(Area).where(Area.code == code)).first():
        session.add(Area(code=code, name=name))
        print(f"✅ Adicionada: {name} ({code})")
session.commit()
print("✔️ Áreas adicionadas com sucesso.")

# ---------------------
# Períodos
# ---------------------
periodos = [
    ("M", "Manhã", "08:00", "14:00"),
    ("T", "Tarde", "14:00", "20:00"),
    ("I", "Intermédio", "10:00", "18:00")
]

for code, name, ini, fim in periodos:
    if not session.exec(select(Period).where(Period.code == code)).first():
        session.add(Period(code=code, name=name, start_time=ini, end_time=fim))
        print(f"✅ Adicionado: {name} ({code})")
session.commit()
print("✔️ Períodos adicionados com sucesso.")

# ---------------------
# Colaboradores
# ---------------------
colaboradores = [
    "Rita Ribeiro", "Verónica Santos", "Filipa Silva", "Luis Charola",
    "Ana Teresa", "Catarina Venâncio", "Rita Ferreira", "Patricia Magno",
    "Paulo Almeida", "Soraya Rodrigues", "Sarah Aloques", "Paulo Morais",
    "Cristina Agostinho", "Daniela Silva", "Beatriz Ribeiro", "Rafaela Pires",
    "Bernardo Coelho", "Érica Martins", "Verónica Abrantes"
]

for nome in colaboradores:
    if not session.exec(select(Employee).where(Employee.name == nome)).first():
        session.add(Employee(name=nome))
        print(f"✅ Adicionado: {nome}")
session.commit()
print("✔️ Colaboradores adicionados com sucesso.")

# ---------------------
# Turnos a partir de CSV
# ---------------------
csv_path = Path("scripts/turnos_base.csv")
if not csv_path.exists():
    print("❌ Ficheiro CSV de turnos não encontrado.")
    exit()

with open(csv_path, encoding='utf-8-sig', newline='') as f:
    reader = csv.DictReader(f, delimiter=';')
    turnos_csv = list(reader)
print(f"🔍 Colunas encontradas no CSV: {reader.fieldnames}")

for row in turnos_csv:
    sigla = row['SIGLA']
    significado = row['SIGNIFICADO']

    partes = sigla.split("-")
    if len(partes) < 2:
        continue

    periodo_code, area_code = partes[0], partes[1]
    periodo = session.exec(select(Period).where(Period.code == periodo_code)).first()
    area = session.exec(select(Area).where(Area.code == area_code)).first()

    if not periodo or not area:
        print(f"⚠️ Ignorado: {sigla} (período ou área inválidos)")
        continue

    if not session.exec(select(ShiftTemplate).where(ShiftTemplate.code_display == sigla)).first():
        session.add(ShiftTemplate(
            code_display=sigla,
            description=significado,
            area_id=area.id,
            period_id=periodo.id
        ))
        print(f"✅ Adicionado: {sigla} → {significado} (Área: {area.id}, Período: {periodo.id})")
session.commit()
print("✔️ Turnos adicionados com sucesso.")

# ---------------------
# Eventos manuais
# ---------------------
exemplo_eventos = [
    ("Rita Ribeiro", date(2025, 8, 12), EventType.FERIAS, None, "Férias programadas"),
    ("Verónica Santos", date(2025, 8, 13), EventType.FOLGA, None, "Folga semanal"),
    ("Filipa Silva", date(2025, 8, 14), EventType.BAIXA, None, "Baixa médica"),
    ("Luis Charola", date(2025, 8, 15), None, "M-L1", "Turno atribuído")
]

for nome_colab, data_ev, tipo_ev, turno_sigla, notas in exemplo_eventos:
    colaborador = session.exec(select(Employee).where(Employee.name == nome_colab)).first()
    if not colaborador:
        continue

    shift_template_id = None
    event_type = tipo_ev
    if turno_sigla:
        turno = session.exec(select(ShiftTemplate).where(ShiftTemplate.code_display == turno_sigla)).first()
        shift_template_id = turno.id if turno else None
        event_type = EventType.SHIFT

    evento = CalendarEvent(
        employee_id=colaborador.id,
        event_date=data_ev,
        event_type=event_type,
        shift_template_id=shift_template_id,
        notes=notas
    )
    session.add(evento)
    print(f"✅ Evento adicionado: {event_type or turno_sigla} → {nome_colab} em {data_ev}")
session.commit()
print("✔️ Eventos manuais inseridos com sucesso.")
