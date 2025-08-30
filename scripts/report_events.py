# scripts/report_events.py
from sqlmodel import Session, select
from db.database import engine
from db.models_definitions import CalendarEvent, Employee, ShiftTemplate

if __name__ == "__main__":
    with Session(engine) as session:
        query = (
            select(
                CalendarEvent.id,
                Employee.name,
                CalendarEvent.event_date,
                CalendarEvent.event_type,
                ShiftTemplate.code_display,
                CalendarEvent.notes
            )
            .join(Employee, Employee.id == CalendarEvent.employee_id)
            .join(ShiftTemplate, ShiftTemplate.id == CalendarEvent.shift_template_id)
            .order_by(CalendarEvent.event_date)
        )
        results = session.exec(query).all()

        print("\n--- Eventos ---")
        for r in results:
            print(f"{r.event_date} | {r.name:15} | {r.event_type:10} | {r.code_display:8} | {r.notes}")
