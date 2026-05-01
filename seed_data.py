#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Script para insertar datos de ejemplo
Crea algunos productos de ejemplo para probar la aplicación
"""

import sys
from app.services.producto_service import ProductoService

def insertar_ejemplos():
    """Inserta productos de ejemplo"""
    
    servicio = ProductoService()
    
    # Datos de ejemplo
    productos_ejemplo = [
        {
            'nombre': 'Laptop Dell XPS 13',
            'descripcion': 'Laptop ultradelgada con procesador Intel i7, 16GB RAM, SSD 512GB',
            'precio': 1299.99,
            'stock': 5
        },
        {
            'nombre': 'Mouse Logitech MX Master',
            'descripcion': 'Mouse inalámbrico de alta precisión para profesionales',
            'precio': 99.99,
            'stock': 15
        },
        {
            'nombre': 'Monitor LG 27"',
            'descripcion': 'Monitor 4K UHD con panel IPS y 144Hz de frecuencia',
            'precio': 599.99,
            'stock': 8
        },
        {
            'nombre': 'Teclado Mecánico Corsair',
            'descripcion': 'Teclado gaming mecánico con switches Cherry MX',
            'precio': 179.99,
            'stock': 12
        },
        {
            'nombre': 'Audífonos Sony WH-1000XM5',
            'descripcion': 'Audífonos inalámbricos con cancelación de ruido activa',
            'precio': 399.99,
            'stock': 10
        },
        {
            'nombre': 'Webcam Logitech 4K',
            'descripcion': 'Cámara web 4K para streaming y videoconferencias profesionales',
            'precio': 149.99,
            'stock': 7
        },
    ]
    
    print("\n" + "="*60)
    print("INSERTOR DE DATOS DE EJEMPLO")
    print("="*60 + "\n")
    
    try:
        print("📍 Insertando productos de ejemplo...\n")
        
        for producto in productos_ejemplo:
            nuevo = servicio.crear_producto(
                producto['nombre'],
                producto['descripcion'],
                producto['precio'],
                producto['stock']
            )
            print(f"✅ {nuevo.nombre} - ${nuevo.precio} - Stock: {nuevo.stock}")
        
        print(f"\n✨ Se insertaron {len(productos_ejemplo)} productos de ejemplo")
        print("\n🚀 La aplicación está lista para usar con datos de prueba.")
        print("   Ejecuta: python app.py\n")
        
    except Exception as e:
        print(f"\n❌ Error al insertar ejemplos: {e}")
        sys.exit(1)

if __name__ == '__main__':
    insertar_ejemplos()
