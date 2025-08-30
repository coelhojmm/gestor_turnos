
# db/database.py

from sqlmodel import SQLModel, create_engine, Session
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "..", "gestor_turnos.db")
DB_URL = f"sqlite:///{DB_PATH}"

engine = create_engine(DB_URL, echo=False)

def create_db_and_tables():
    from db.models_definitions import Employee, Area, Period, ShiftTemplate, CalendarEvent
    SQLModel.metadata.create_all(engine)

def get_session():
    return Session(engine)


if __name__ == "__main__":
    print("BASE_DIR:", BASE_DIR)
    print("DB_PATH:", DB_PATH)
    print("DB_URL:", DB_URL)