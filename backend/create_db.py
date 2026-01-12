"""
Script para crear las tablas de la base de datos
"""
from run import app
from backend.app.models.database import db

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
        print("✓ Tablas creadas correctamente en FE.db")
