# limpar_eventos_turnos.py
# Apaga todos os eventos (CalendarEvent) e turnos (ShiftTemplate) da base de dados

from sqlmodel import Session
from sqlalchemy import text
from db.database import engine
from db.models_definitions import CalendarEvent, ShiftTemplate

with Session(engine) as session:
    num_eventos = session.exec(text("SELECT COUNT(*) FROM calendarevent")).first()[0]
    num_turnos = session.exec(text("SELECT COUNT(*) FROM shifttemplate")).first()[0]

    print(f"Vais apagar {num_eventos} eventos e {num_turnos} turnos.")
    confirm = input("Queres continuar? (s/n): ")

    if confirm.lower() == "s":
        session.exec(text("DELETE FROM calendarevent"))
        session.exec(text("DELETE FROM shifttemplate"))
        session.commit()
        print("Todos os eventos e turnos foram apagados com sucesso.")
    else:
        print("Operação cancelada.")
