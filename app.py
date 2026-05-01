#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Aplicación MVC de Gestión de Productos con Flask y MySQL
Estructura: Models, Controllers, Services, Repository
"""

import os
import sys
from app import create_app
from app.services.producto_service import ProductoService

# Crear aplicación
app = create_app(os.environ.get('FLASK_ENV', 'development'))

# Configuración de variables de entorno
app.config['TEMPLATES_AUTO_RELOAD'] = True
app.secret_key = 'dev-secret-key-change-in-production'

def inicializar_base_datos():
    """Inicializar la base de datos al arrancar la aplicación"""
    print("\n" + "="*50)
    print("Inicializando Base de Datos...")
    print("="*50)
    try:
        servicio = ProductoService()
        servicio.inicializar_base_datos()
        print("✓ Base de datos inicializada correctamente")
    except Exception as e:
        print(f"⚠ Error al inicializar BD: {e}")
        print("Continúa sin inicializar la BD automáticamente")

@app.template_filter('currency')
def format_currency(value):
    """Filtro para formato de moneda"""
    try:
        return f"${float(value):.2f}"
    except (ValueError, TypeError):
        return "$0.00"

@app.before_request
def before_request():
    """Hook ejecutado antes de cada solicitud"""
    pass

@app.after_request
def after_request(response):
    """Hook ejecutado después de cada solicitud"""
    # Deshabilitar caché para desarrollo
    response.headers['Cache-Control'] = 'no-store, no-cache, must-revalidate, max-age=0'
    response.headers['Pragma'] = 'no-cache'
    response.headers['Expires'] = '0'
    response.headers['X-UA-Compatible'] = 'IE=edge'
    response.headers['X-Content-Type-Options'] = 'nosniff'
    return response

@app.errorhandler(404)
def not_found(error):
    """Manejo de error 404"""
    return """
    <html>
    <head>
        <title>Página no encontrada</title>
        <style>
            body { font-family: Arial; text-align: center; padding: 50px; }
            h1 { color: #ef4444; }
        </style>
    </head>
    <body>
        <h1>404 - Página no encontrada</h1>
        <p>Lo sentimos, la página que buscas no existe.</p>
        <a href="/">Volver al inicio</a>
    </body>
    </html>
    """, 404

@app.errorhandler(500)
def internal_error(error):
    """Manejo de error 500"""
    return """
    <html>
    <head>
        <title>Error del servidor</title>
        <style>
            body { font-family: Arial; text-align: center; padding: 50px; }
            h1 { color: #ef4444; }
        </style>
    </head>
    <body>
        <h1>500 - Error del servidor</h1>
        <p>Algo salió mal. Por favor, intenta más tarde.</p>
        <a href="/">Volver al inicio</a>
    </body>
    </html>
    """, 500

if __name__ == '__main__':
    # Inicializar BD al arrancar
    inicializar_base_datos()
    
    # Ejecutar servidor
    print("\n" + "="*50)
    print("Iniciando Aplicación Flask...")
    print("="*50)
    print("🌐 Abre tu navegador en: http://localhost:5000")
    print("Presiona CTRL+C para detener el servidor")
    print("="*50 + "\n")
    
    app.run(
        host='0.0.0.0',
        port=5000,
        debug=True,
        use_reloader=True
    )
