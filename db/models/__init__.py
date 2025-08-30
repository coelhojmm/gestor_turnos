# db/models/__init__.py

# db/models/__init__.py

"""
Inicializa os modelos de dados para o projeto.
Importa todos os modelos definidos em models_definitions.py.
"""

from db.models_definitions import (
    EventType,
    Employee,
    Area,
    Period,
    ShiftTemplate,
    CalendarEvent,
)
