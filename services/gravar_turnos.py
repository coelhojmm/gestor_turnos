# services/gravar_turnos.py
# Função para gravar os turnos editados na base de dados, a partir da interface semanal

from sqlmodel import select
from db.models_definitions import CalendarEvent, Employee, ShiftTemplate, EventType

def gravar_turnos(edited_df, dates_week, session):
    """
    Grava os turnos alterados manualmente no front-end na base de dados.
    Apaga eventos antigos da semana e insere os novos com base no DataFrame editado.
    """
    erros = []

    # Mapeamento rápido por nome para ID
    colaboradores = {c.name: c for c in session.exec(select(Employee).where(Employee.active == True)).all()}
    turnos = {t.code_display: t for t in session.exec(select(ShiftTemplate)).all()}

    # 1. Apagar eventos antigos daquela semana
    session.exec(
        select(CalendarEvent)
        .where(CalendarEvent.event_date.in_(dates_week))
    ).delete()
    session.commit()

    # 2. Inserir eventos a partir do DataFrame editado
    for _, row in edited_df.iterrows():
        nome = row["Colaborador"]
        colaborador = colaboradores.get(nome)

        if not colaborador:
            erros.append(f"Colaborador não encontrado: {nome}")
            continue

        for dia in dates_week:
            valor = row.get(dia.strftime("%A"))
            if not valor:
                continue  # célula vazia

            shift = turnos.get(valor)

            novo_evento = CalendarEvent(
                employee_id=colaborador.id,
                event_date=dia,
                shift_template_id=shift.id if shift else None,
                event_type=EventType.SHIFT if shift else EventType.OUTRO,
                notes="Gerado pela edição semanal"
            )
            session.add(novo_evento)

    session.commit()
    return erros
