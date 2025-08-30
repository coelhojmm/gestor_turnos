# scripts/reset_events.py
from __future__ import annotations

from datetime import date, timedelta
from sqlmodel import Session, select
from db.database import engine
from db.models_definitions import (
    Employee,
    ShiftTemplate,
    CalendarEvent,
    EventType,
)

# ==========================
# CONFIGURAÇÃO RÁPIDA
# ==========================
EMPLOYEE_NAME = "Luis Charola"   # <- ajusta aqui
TEMPLATE_CODE = "M1"             # <- ajusta aqui

START_DATE = date(2025, 8, 4)    # <- início da semana/intervalo
DAYS = 5                         # nº de dias a repor (ex.: 5 dias úteis)

# Se True, apaga TODOS os eventos do colaborador (independente da data)
FULL_RESET_ALL = False
# ==========================


def main():
    with Session(engine) as session:
        # 1) Confirmar colaborador
        emp = session.exec(
            select(Employee).where(Employee.name == EMPLOYEE_NAME)
        ).first()
        if emp is None:
            print(f"[ERRO] Colaborador '{EMPLOYEE_NAME}' não encontrado.")
            print("Colaboradores disponíveis:")
            for e in session.exec(select(Employee)).all():
                print(" -", e.name)
            return

        # 2) Confirmar template
        st = session.exec(
            select(ShiftTemplate).where(ShiftTemplate.code_display == TEMPLATE_CODE)
        ).first()
        if st is None:
            print(f"[ERRO] ShiftTemplate '{TEMPLATE_CODE}' não encontrado.")
            print("Alguns disponíveis:")
            for t in session.exec(select(ShiftTemplate)).all()[:20]:
                print(" -", t.code_display)
            return

        # 3) Apagar eventos
        if FULL_RESET_ALL:
            deleted = session.exec(
                select(CalendarEvent).where(CalendarEvent.employee_id == emp.id)
            ).all()
            for d in deleted:
                session.delete(d)
            session.commit()
            print(f"[OK] Apagados TODOS os {len(deleted)} eventos de {EMPLOYEE_NAME}.")
        else:
            end_date = START_DATE + timedelta(days=DAYS)
            deleted = session.exec(
                select(CalendarEvent)
                .where(CalendarEvent.employee_id == emp.id)
                .where(CalendarEvent.event_date >= START_DATE)
                .where(CalendarEvent.event_date < end_date)
            ).all()
            for d in deleted:
                session.delete(d)
            session.commit()
            print(
                f"[OK] Apagados {len(deleted)} eventos de {EMPLOYEE_NAME} "
                f"entre {START_DATE} e {end_date - timedelta(days=1)}."
            )

        # 4) Inserir novamente (se não quiseres reinserir, comenta este bloco)
        records = []
        for i in range(DAYS):
            d = START_DATE + timedelta(days=i)
            records.append(
                CalendarEvent(
                    employee_id=emp.id,
                    event_date=d,
                    event_type=EventType.SHIFT,
                    shift_template_id=st.id,
                    notes="Reset & reinsert (teste)",
                )
            )

        session.add_all(records)
        session.commit()
        print(f"[OK] Inseridos {len(records)} novos eventos para {EMPLOYEE_NAME} ({TEMPLATE_CODE}).")


if __name__ == "__main__":
    main()
    print("Done.")
