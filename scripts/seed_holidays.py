# scripts/seed_holidays.py

"""
Este script cria eventos especiais do tipo FERIADO e DOMINGO automaticamente na base de dados,
com base em regras simples e datas fornecidas. Os eventos são inseridos na tabela CalendarEvent
para que não possam ser atribuídos turnos nesses dias.

Notas:
- Os feriados usados aqui são apenas exemplos nacionais fixos em Portugal.
- Domingos são identificados automaticamente pelo weekday = 6.
- Não são atribuídos a nenhum colaborador (employee_id = None).
"""

from sqlmodel import Session
from db.database import engine
from db.models_definitions import CalendarEvent, EventType
from datetime import date, datetime, timedelta

# Lista de feriados nacionais fixos (Portugal) - YYYY-MM-DD
feriados_fixos = [
    (1, 1),     # Ano Novo
    (4, 25),    # 25 de Abril
    (5, 1),     # Dia do Trabalhador
    (6, 10),    # Dia de Portugal
    (8, 15),    # Assunção de Maria
    (10, 5),    # Implant. República
    (11, 1),    # Todos os Santos
    (12, 1),    # Restauração Independência
    (12, 8),    # Imaculada Conceição
    (12, 25),   # Natal
]

# Define o intervalo de datas a considerar
ano = 2025
inicio = date(ano, 1, 1)
fim = date(ano, 12, 31)

# Gera todas as datas dentro do intervalo
todas_datas = [inicio + timedelta(days=i) for i in range((fim - inicio).days + 1)]

# Iniciar sessão
with Session(engine) as session:
    inseridos = 0

    for d in todas_datas:
        tipo = None

        if d.weekday() == 6:
            tipo = EventType.FOLGA  # domingo
        elif (d.month, d.day) in feriados_fixos:
            tipo = EventType.FERIAS  # feriado tratado como evento não programável

        if tipo:
            existente = session.exec(
                """
                SELECT * FROM calendarevent 
                WHERE event_date = :data AND event_type = :tipo AND employee_id IS NULL
                """,
                {"data": d, "tipo": tipo.value},
            ).first()

            if not existente:
                evento = CalendarEvent(
                    event_date=d,
                    event_type=tipo,
                    employee_id=None,
                    notes="Feriado" if tipo == EventType.FERIAS else "Domingo",
                    created_at=datetime.utcnow()
                )
                session.add(evento)
                inseridos += 1

    session.commit()
    print(f"✅ Eventos especiais inseridos: {inseridos}")

print("✔️ Script concluído com sucesso.")
