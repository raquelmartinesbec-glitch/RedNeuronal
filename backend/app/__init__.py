from flask import Flask
from flask_login import LoginManager
from backend.app.models.database import db
from backend.app.models.user import User
import os
import logging


def create_app():
    """Factory pattern para crear la aplicación Flask"""
    app = Flask(
        __name__,
        template_folder='../../frontend/templates',
        static_folder='../../frontend/static'
    )
    
    # Configurar logging
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    # Configuración
    app.config['SECRET_KEY'] = os.environ.get("FLASK_SECRET_KEY", "cambia-esto-en-produccion")
    basedir = os.path.abspath(os.path.dirname(__file__))
    db_path = os.path.join(basedir, '..', '..', 'database', 'FE.db')
    app.config['SQLALCHEMY_DATABASE_URI'] = f"sqlite:///{db_path}"
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    # Inicializar extensiones
    db.init_app(app)
    
    # Configurar login manager
    login_manager = LoginManager(app)
    login_manager.login_view = "auth.login"
    login_manager.login_message = "Por favor, inicia sesión para continuar."
    
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))
    
    # Registrar blueprints
    from backend.app.routes.main_routes import main_bp
    from backend.app.routes.auth_routes import auth_bp
    
    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp)
    
    # Manejadores de errores
    @app.errorhandler(404)
    def not_found_error(error):
        from flask import render_template
        return render_template('errors/404.html'), 404
    
    @app.errorhandler(500)
    def internal_error(error):
        from flask import render_template
        db.session.rollback()
        app.logger.error(f'Error 500: {error}')
        return render_template('errors/500.html'), 500
    
    # Crear tablas y usuario admin
    with app.app_context():
        db.create_all()
        if not User.query.filter_by(username="admin").first():
            admin = User(username="admin")
            admin.set_password("admin")
            db.session.add(admin)
            db.session.commit()
            app.logger.info("Usuario admin creado (usuario: admin, contraseña: admin)")
        else:
            app.logger.info("Ya existe un usuario admin")
    
    return app
