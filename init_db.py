#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Script para inicializar la base de datos
Crea la base de datos y la tabla de productos
"""

import sys
from app.services.producto_service import ProductoService

def main():
    print("\n" + "="*60)
    print("INICIALIZADOR DE BASE DE DATOS - GESTIÓN DE PRODUCTOS")
    print("="*60 + "\n")
    
    try:
        servicio = ProductoService()
        
        print("📍 Iniciando proceso de inicialización...")
        print("1️⃣  Creando base de datos...")
        servicio.inicializar_base_datos()
        
        print("\n✅ Base de datos inicializada exitosamente!")
        print("\nℹ️  Información:")
        print("   - Base de datos: productos_db")
        print("   - Tabla: productos")
        print("   - Columnas: id, nombre, descripcion, precio, stock")
        print("   - Campos de auditoría: created_at, updated_at")
        
        print("\n🚀 La aplicación está lista para usar.")
        print("   Ejecuta: python app.py\n")
        
    except Exception as e:
        print(f"\n❌ Error durante la inicialización: {e}")
        print("\n⚠️  Verifica:")
        print("   1. MySQL está ejecutándose")
        print("   2. Las credenciales en config.py son correctas")
        print("   3. Tienes permisos para crear base de datos")
        sys.exit(1)

if __name__ == '__main__':
    main()
