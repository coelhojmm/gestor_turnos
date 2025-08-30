# scripts/create_db.py

"""
Este script cria a base de dados e todas as tabelas definidas nos modelos.
"""

from db.database import create_db_and_tables

if __name__ == "__main__":
    create_db_and_tables()
    print("✅ Base de dados e tabelas criadas com sucesso.")
