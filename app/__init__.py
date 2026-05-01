from flask import Flask
from config import config

def create_app(config_name='development'):
    """Factory function para crear la aplicación Flask"""
    app = Flask(__name__, 
                template_folder='templates', 
                static_folder='static')
    
    # Cargar configuración
    app.config.from_object(config[config_name])
    
    # Registrar blueprints
    from app.controllers.producto_controller import producto_bp
    app.register_blueprint(producto_bp, url_prefix='/')
    
    return app
