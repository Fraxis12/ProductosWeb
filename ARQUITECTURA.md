# 🏗️ ARQUITECTURA MVC DEL PROYECTO

## DIAGRAMA VISUAL DE LA APLICACIÓN

```
┌─────────────────────────────────────────────────────────────────────────┐
│                          NAVEGADOR (USUARIO)                            │
└─────────────────────────┬───────────────────────────────────────────────┘
                          │ HTTP Request (GET/POST)
                          │
          ┌───────────────▼──────────────────────────────┐
          │   FLASK APP (app.py)                         │
          │   - Configuración                            │
          │   - Manejo de errores                        │
          │   - Filtros de templates                     │
          └───────────────┬──────────────────────────────┘
                          │
          ┌───────────────▼──────────────────────────────┐
          │   BLUEPRINTS & ROUTES                        │
          │   (producto_controller.py)                   │
          │   - GET /                                    │
          │   - GET/POST /crear                          │
          │   - GET/POST /editar/<id>                    │
          │   - GET /ver/<id>                            │
          │   - POST /eliminar/<id>                      │
          │   - GET /api/productos                       │
          └───────────────┬──────────────────────────────┘
                          │
          ┌───────────────▼──────────────────────────────┐
          │   SERVICE LAYER                              │
          │   (producto_service.py)                      │
          │   - Lógica de negocio                        │
          │   - Validaciones                             │
          │   - Transformaciones de datos                │
          └───────────────┬──────────────────────────────┘
                          │
          ┌───────────────▼──────────────────────────────┐
          │   REPOSITORY PATTERN                         │
          │   (producto_repository.py)                   │
          │   - Acceso a datos                           │
          │   - Consultas SQL                            │
          │   - Mapeo a objetos                          │
          └───────────────┬──────────────────────────────┘
                          │
          ┌───────────────▼──────────────────────────────┐
          │   MYSQL DATABASE                             │
          │   - Table: productos                         │
          │   - Columns: id, nombre, descripcion,        │
          │             precio, stock, timestamps        │
          └──────────────────────────────────────────────┘


┌──────────────────────────────────────────────────────────────┐
│                    FLUJO DE SOLICITUD                         │
└──────────────────────────────────────────────────────────────┘

1. USUARIO HACE CLICK (Interfaz HTML)
   ↓
2. NAVEGADOR ENVÍA HTTP REQUEST
   ↓
3. CONTROLLER RECIBE LA SOLICITUD
   - Valida parámetros
   - Extrae datos del formulario
   ↓
4. SERVICE PROCESA LÓGICA
   - Valida datos (nombre, precio, stock)
   - Aplica reglas de negocio
   - Llama al Repository
   ↓
5. REPOSITORY ACCEDE A LA BD
   - Ejecuta query SQL
   - Mapea resultados a objetos Python
   - Retorna datos al Service
   ↓
6. SERVICE RETORNA DATOS AL CONTROLLER
   ↓
7. CONTROLLER PREPARA RESPUESTA
   - Renderiza HTML con datos
   - O retorna JSON para API
   ↓
8. NAVEGADOR RECIBE RESPUESTA
   ↓
9. USUARIO VE LA PÁGINA ACTUALIZADA ✓


┌──────────────────────────────────────────────────────────────┐
│                   ESTRUCTURA DE CARPETAS                      │
└──────────────────────────────────────────────────────────────┘

app/
├── models/
│   └── producto.py
│       └── class Producto(id, nombre, descripcion, precio, stock)
│           - to_dict()
│           - __repr__()
│
├── repository/
│   └── producto_repository.py
│       └── class ProductoRepository()
│           - obtener_todos()
│           - obtener_por_id(id)
│           - crear(producto)
│           - actualizar(producto)
│           - eliminar(id)
│           - crear_tabla()
│           - crear_base_datos()
│
├── services/
│   └── producto_service.py
│       └── class ProductoService()
│           - obtener_todos_productos()
│           - obtener_producto_por_id(id)
│           - crear_producto(nombre, desc, precio, stock)
│           - actualizar_producto(id, ...)
│           - eliminar_producto(id)
│           - inicializar_base_datos()
│
├── controllers/
│   └── producto_controller.py
│       └── Blueprint 'producto'
│           - index() → GET /
│           - crear() → GET/POST /crear
│           - editar(id) → GET/POST /editar/<id>
│           - ver(id) → GET /ver/<id>
│           - eliminar(id) → POST /eliminar/<id>
│           - api_productos() → GET /api/productos
│           - api_producto(id) → GET /api/producto/<id>
│
├── templates/
│   ├── base.html (Plantilla padre)
│   ├── index.html (Listado)
│   ├── crear.html (Formulario crear)
│   ├── editar.html (Formulario editar)
│   └── ver.html (Detalles)
│
└── static/
    └── style.css (Estilos modernos)


┌──────────────────────────────────────────────────────────────┐
│                    FLUJO DE CREAR PRODUCTO                    │
└──────────────────────────────────────────────────────────────┘

1. Usuario visita /crear
   ↓ (GET)
2. Controller retorna formulario crear.html
   ↓
3. Usuario llena el formulario
   - nombre: "Laptop"
   - descripcion: "Dell XPS"
   - precio: 999.99
   - stock: 5
   ↓
4. Usuario click en "Crear Producto"
   ↓ (POST /crear)
5. Controller.crear() recibe datos
   ↓
6. Controller llama:
   ProductoService.crear_producto(nombre, desc, precio, stock)
   ↓
7. Service valida:
   - ¿nombre vacío? → Error
   - ¿nombre > 100 chars? → Error
   - ¿precio < 0? → Error
   - ¿stock < 0? → Error
   ↓
8. Si todo OK, Service llama:
   ProductoRepository.crear(producto)
   ↓
9. Repository ejecuta:
   INSERT INTO productos (nombre, descripcion, precio, stock)
   VALUES ('Laptop', 'Dell XPS', 999.99, 5)
   ↓
10. MySQL inserta y retorna ID = 123
    ↓
11. Repository mapea fila a Producto(123, "Laptop", ...)
    ↓
12. Service retorna Producto al Controller
    ↓
13. Controller muestra mensaje: "✅ Producto 'Laptop' creado"
    ↓
14. Controller redirige a GET /
    ↓
15. Usuario ve el nuevo producto en la lista ✓


┌──────────────────────────────────────────────────────────────┐
│                   PATRONES DE DISEÑO USADOS                   │
└──────────────────────────────────────────────────────────────┘

1. MVC (Model-View-Controller)
   - Model: producto.py
   - View: templates HTML
   - Controller: producto_controller.py

2. Repository Pattern
   - Abstrae acceso a datos
   - Permite cambiar BD fácilmente
   - Centraliza queries SQL

3. Service Pattern
   - Lógica de negocio separada
   - Validaciones reutilizables
   - Fácil de testear

4. Factory Pattern
   - create_app() en __init__.py
   - Crea instancias de Flask app

5. Blueprint Pattern
   - Modulariza rutas
   - Fácil de extender con más módulos


┌──────────────────────────────────────────────────────────────┐
│                    FLUJO DE DATOS (EJEMPLO)                   │
└──────────────────────────────────────────────────────────────┘

╔════════════════════════════════════════════════════════════════╗
║ USUARIO CLICA "Ver Detalles" en producto ID=5                ║
╚════════════════════════════════════════════════════════════════╝
         │
         ▼
    GET /ver/5
         │
         ▼
┌─ CONTROLLER ─────────────────────────────────────────────┐
│ 1. Extrae ID = 5 del URL                                 │
│ 2. Llama: ProductoService.obtener_producto_por_id(5)    │
└────────────┬────────────────────────────────────────────┘
             │
             ▼
┌─ SERVICE ─────────────────────────────────────────────────┐
│ 1. Valida: ¿ID es válido? SI ✓                            │
│ 2. Llama: ProductoRepository.obtener_por_id(5)           │
└────────────┬────────────────────────────────────────────┘
             │
             ▼
┌─ REPOSITORY ──────────────────────────────────────────────┐
│ 1. Ejecuta: SELECT * FROM productos WHERE id = 5        │
│ 2. MySQL retorna:                                        │
│    (5, 'Laptop', 'Dell XPS', 999.99, 5, timestamp)      │
│ 3. Mapea a Producto(id=5, nombre='Laptop', ...)         │
│ 4. Retorna Producto al Service                          │
└────────────┬────────────────────────────────────────────┘
             │
             ▼
┌─ SERVICE ─────────────────────────────────────────────────┐
│ Retorna Producto al Controller                            │
└────────────┬────────────────────────────────────────────┘
             │
             ▼
┌─ CONTROLLER ──────────────────────────────────────────────┐
│ 1. Recibe: Producto(id=5, nombre='Laptop', ...)         │
│ 2. Renderiza: render_template('ver.html', producto=...) │
│ 3. HTML se completa con datos del producto               │
│ 4. Envía HTTP Response al navegador                      │
└────────────┬────────────────────────────────────────────┘
             │
             ▼
╔════════════════════════════════════════════════════════════════╗
║ NAVEGADOR RECIBE Y MUESTRA PÁGINA CON DETALLES               ║
║ Titulo: "Laptop"                                              ║
║ ID: #5                                                        ║
║ Descripción: "Dell XPS"                                       ║
║ Precio: $999.99                                               ║
║ Stock: 5 unidades                                             ║
║ Botones: Editar, Eliminar                                     ║
╚════════════════════════════════════════════════════════════════╝


┌──────────────────────────────────────────────────────────────┐
│                      VENTAJAS DEL DISEÑO                       │
└──────────────────────────────────────────────────────────────┘

✅ SEPARACIÓN DE RESPONSABILIDADES
   - Cada clase tiene UN propósito
   - Fácil de mantener y modificar

✅ REUTILIZABLE
   - Mismo servicio para web y API
   - Mismo repositorio para múltiples servicios

✅ TESTEABLE
   - Cada componente se puede probar independientemente
   - Inyección de dependencias posible

✅ ESCALABLE
   - Fácil agregar más modelos
   - Estructura clara para nuevas features

✅ FLEXIBLE
   - Cambiar BD sin cambiar servicios
   - Cambiar servicios sin cambiar controllers

---

¡Este es un proyecto profesional con arquitectura sólida! 🏗️

