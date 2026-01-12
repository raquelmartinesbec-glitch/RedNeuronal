"""Configuración de la aplicación"""
import os


class Config:
    """Configuración base"""
    SECRET_KEY = os.environ.get("FLASK_SECRET_KEY", "cambia-esto-en-produccion")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Directorio base
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))
    
    # Logging
    LOG_LEVEL = os.environ.get("LOG_LEVEL", "INFO")


class DevelopmentConfig(Config):
    """Configuración de desarrollo"""
    DEBUG = True
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "DATABASE_URL",
        f"sqlite:///{os.path.join(Config.BASE_DIR, '..', 'database', 'FE.db')}"
    )


class ProductionConfig(Config):
    """Configuración de producción"""
    DEBUG = False
    SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URL")
    
    # Seguridad adicional
    SESSION_COOKIE_SECURE = True
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = 'Lax'


class TestingConfig(Config):
    """Configuración de testing"""
    TESTING = True
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"
    WTF_CSRF_ENABLED = False


# Mapeo de configuraciones
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}
