# db/models/base.py

"""
Define a base comum para todos os modelos SQLModel.
Inclui configurações comuns e facilitar futuras extensões.
"""

from sqlmodel import SQLModel

class BaseModel(SQLModel):
    pass
