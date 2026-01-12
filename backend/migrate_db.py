"""Script de migración de base de datos usando Flask-Migrate"""
from flask_migrate import Migrate, init, migrate, upgrade
from run import app
from backend.app.models.database import db

# Inicializar Flask-Migrate
migrate_obj = Migrate(app, db)

if __name__ == "__main__":
    with app.app_context():
        print("=" * 50)
        print("SISTEMA DE MIGRACIONES DE BASE DE DATOS")
        print("=" * 50)
        print("\nOpciones:")
        print("1. Inicializar migraciones (solo primera vez)")
        print("2. Crear migración automática")
        print("3. Aplicar migraciones")
        print("4. Crear todas las tablas (sin migraciones)")
        
        opcion = input("\nSeleccione una opción (1-4): ").strip()
        
        if opcion == "1":
            print("\n[INFO] Inicializando sistema de migraciones...")
            init()
            print("[✓] Sistema de migraciones inicializado en 'migrations/'")
            
        elif opcion == "2":
            mensaje = input("Mensaje de migración: ").strip()
            if not mensaje:
                mensaje = "Auto-migración"
            print(f"\n[INFO] Creando migración: {mensaje}...")
            migrate(message=mensaje)
            print("[✓] Migración creada exitosamente")
            
        elif opcion == "3":
            print("\n[INFO] Aplicando migraciones pendientes...")
            upgrade()
            print("[✓] Migraciones aplicadas exitosamente")
            
        elif opcion == "4":
            print("\n[INFO] Creando todas las tablas...")
            db.create_all()
            print("[✓] Tablas creadas exitosamente")
            
        else:
            print("[ERROR] Opción no válida")
