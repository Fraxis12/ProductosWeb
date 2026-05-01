# 📦 Gestión de Productos - Aplicación MVC con Flask y MySQL

Una aplicación web moderna para gestionar un catálogo de productos con arquitectura MVC, utilizando Flask para el backend, MySQL para la base de datos, y una interfaz responsiva y amigable.

## 🎯 Características

- ✅ **CRUD Completo** - Crear, Leer, Actualizar y Eliminar productos
- ✅ **Arquitectura MVC** - Separación clara de responsabilidades
- ✅ **Patrón Repository** - Abstracción de acceso a datos
- ✅ **Patrón Service** - Lógica de negocio centralizada
- ✅ **Validación de Datos** - Validaciones robustas en el servidor
- ✅ **Interfaz Moderna** - Diseño responsivo y atractivo
- ✅ **API REST** - Endpoints JSON para integración
- ✅ **Base de Datos MySQL** - Almacenamiento confiable
- ✅ **Manejo de Errores** - Gestión completa de excepciones

## 📋 Requisitos Previos

Antes de comenzar, asegúrate de tener instalado:

- **Python** >= 3.8
- **MySQL Server** >= 5.7
- **pip** (gestor de paquetes de Python)
- **Git** (opcional, para clonar el repositorio)

### Verificar instalaciones

```bash
# Verificar Python
python --version

# Verificar MySQL
mysql --version

# Verificar pip
pip --version
```

## 🚀 Instalación y Configuración

### Paso 1: Clonar o descargar el proyecto

```bash
# Si tienes git instalado
git clone <url-del-repositorio>
cd mvc03

# O descarga el archivo .zip y descomprime
```

### Paso 2: Crear y activar el entorno virtual

**En Windows:**
```bash
# Crear entorno virtual
python -m venv venv

# Activar entorno virtual
venv\Scripts\activate
```

**En macOS/Linux:**
```bash
# Crear entorno virtual
python3 -m venv venv

# Activar entorno virtual
source venv/bin/activate
```

### Paso 3: Instalar las dependencias

```bash
# Asegúrate de que el entorno virtual está activado
pip install -r requirements.txt
```

Las dependencias que se instalarán son:
- **Flask** (3.0.0) - Framework web
- **mysql-connector-python** (8.2.0) - Conector MySQL
- **Werkzeug** (3.0.1) - Utilidades WSGI
- **python-dotenv** (1.0.0) - Manejo de variables de entorno

### Paso 4: Configurar MySQL

#### Opción A: Usando línea de comandos MySQL

```bash
# Abre MySQL en tu terminal
mysql -u root -p

# Ejecuta estos comandos
CREATE DATABASE productos_db;
CREATE USER 'usuario'@'localhost' IDENTIFIED BY 'contraseña123';
GRANT ALL PRIVILEGES ON productos_db.* TO 'usuario'@'localhost';
FLUSH PRIVILEGES;
EXIT;
```

#### Opción B: Usando MySQL Workbench

1. Abre MySQL Workbench
2. Crea una nueva conexión o usa la existente
3. Ejecuta el script anterior en una nueva pestaña de consultas

### Paso 5: Configurar credenciales de la base de datos

Edita el archivo `config.py` con tus credenciales de MySQL:

```python
# En config.py, modifica esta sección:

class Config:
    MYSQL_HOST = 'localhost'      # Host de MySQL
    MYSQL_USER = 'usuario'        # Usuario MySQL
    MYSQL_PASSWORD = 'contraseña123'  # Contraseña
    MYSQL_DB = 'productos_db'     # Nombre de la BD
```

**Alternativa:** Usa variables de entorno

Crea un archivo `.env` en la raíz del proyecto:

```
MYSQL_HOST=localhost
MYSQL_USER=usuario
MYSQL_PASSWORD=contraseña123
MYSQL_DB=productos_db
FLASK_ENV=development
SECRET_KEY=tu-clave-secreta-aqui
```

## 🎮 Ejecutar la Aplicación

Asegúrate de que MySQL está ejecutándose, luego:

```bash
# Asegúrate de que el entorno virtual está activado
# Windows: venv\Scripts\activate
# macOS/Linux: source venv/bin/activate

# Ejecuta la aplicación
python app.py
```

Deberías ver un mensaje como:

```
==================================================
Inicializando Base de Datos...
==================================================
✓ Base de datos inicializada correctamente

==================================================
Iniciando Aplicación Flask...
==================================================
🌐 Abre tu navegador en: http://localhost:5000
Presiona CTRL+C para detener el servidor
==================================================
```

Abre tu navegador y dirígete a: **http://localhost:5000**

## 📖 Estructura del Proyecto

```
mvc03/
├── app/
│   ├── __init__.py              # Factory de la aplicación Flask
│   ├── models/
│   │   ├── __init__.py
│   │   └── producto.py          # Modelo de Producto
│   ├── controllers/
│   │   ├── __init__.py
│   │   └── producto_controller.py   # Rutas y lógica de solicitud
│   ├── services/
│   │   ├── __init__.py
│   │   └── producto_service.py  # Lógica de negocio
│   ├── repository/
│   │   ├── __init__.py
│   │   └── producto_repository.py   # Acceso a datos (BD)
│   ├── templates/
│   │   ├── base.html            # Template base
│   │   ├── index.html           # Listado de productos
│   │   ├── crear.html           # Formulario de creación
│   │   ├── editar.html          # Formulario de edición
│   │   └── ver.html             # Vista de detalle
│   └── static/
│       └── style.css            # Estilos CSS
├── app.py                       # Punto de entrada
├── config.py                    # Configuración de la app
├── requirements.txt             # Dependencias de Python
├── README.md                    # Este archivo
└── venv/                        # Entorno virtual (se crea al instalar)
```

## 🔄 Flujo de Arquitectura MVC

```
SOLICITUD HTTP
      ↓
┌─────────────────────────────────────┐
│ CONTROLLER (Controlador)            │
│ ├─ Maneja solicitudes HTTP          │
│ ├─ Valida parámetros               │
│ └─ Llama al Service                │
└────────────┬────────────────────────┘
             ↓
┌─────────────────────────────────────┐
│ SERVICE (Servicio)                  │
│ ├─ Lógica de negocio               │
│ ├─ Validaciones complejas          │
│ └─ Llama al Repository             │
└────────────┬────────────────────────┘
             ↓
┌─────────────────────────────────────┐
│ REPOSITORY (Repositorio)            │
│ ├─ Acceso a datos                  │
│ ├─ Consultas SQL                   │
│ └─ Mapeo a objetos                 │
└────────────┬────────────────────────┘
             ↓
        MYSQL DATABASE
```

## 📝 Ejemplo de Uso

### 1. Crear un Producto

**URL:** `POST /crear`

**Formulario HTML:**
```html
<form method="POST" action="/crear">
    <input type="text" name="nombre" placeholder="Nombre">
    <textarea name="descripcion"></textarea>
    <input type="number" name="precio" step="0.01">
    <input type="number" name="stock">
    <button type="submit">Crear</button>
</form>
```

**API REST:**
```bash
curl -X POST http://localhost:5000/api/productos \
  -H "Content-Type: application/json" \
  -d '{
    "nombre": "Laptop",
    "descripcion": "Laptop de alta performance",
    "precio": 999.99,
    "stock": 5
  }'
```

### 2. Ver todos los productos

**URL:** `GET /` o `GET /api/productos`

### 3. Ver detalle de un producto

**URL:** `GET /ver/<id>` o `GET /api/producto/<id>`

### 4. Actualizar un producto

**URL:** `POST /editar/<id>`

### 5. Eliminar un producto

**URL:** `POST /eliminar/<id>`

## 🔗 Endpoints Disponibles

| Método | Ruta | Descripción |
|--------|------|-------------|
| GET | `/` | Listar todos los productos |
| GET | `/crear` | Mostrar formulario de creación |
| POST | `/crear` | Crear nuevo producto |
| GET | `/ver/<id>` | Ver detalles de un producto |
| GET | `/editar/<id>` | Mostrar formulario de edición |
| POST | `/editar/<id>` | Actualizar un producto |
| POST | `/eliminar/<id>` | Eliminar un producto |
| GET | `/api/productos` | API - Listar productos (JSON) |
| GET | `/api/producto/<id>` | API - Obtener producto (JSON) |

## 🗄️ Estructura de la Base de Datos

### Tabla: productos

| Campo | Tipo | Restricciones |
|-------|------|---------------|
| id | INT | PRIMARY KEY, AUTO_INCREMENT |
| nombre | VARCHAR(100) | NOT NULL |
| descripcion | TEXT | NULL |
| precio | DECIMAL(10,2) | NOT NULL |
| stock | INT | NOT NULL, DEFAULT 0 |
| created_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP |
| updated_at | TIMESTAMP | AUTO_UPDATE |

## 🎨 Características de la Interfaz

- **Diseño Responsivo** - Funciona en desktop, tablet y móvil
- **Colores Modernos** - Paleta de colores atractiva
- **Iconos Emoji** - Interfaz intuitiva y amigable
- **Animaciones Suaves** - Transiciones y efectos visuales
- **Validación del Cliente** - Retroalimentación inmediata
- **Mensajes de Estado** - Alertas de éxito/error

## 🐛 Solución de Problemas

### Error: "mysql.connector.errors.DatabaseError"

**Problema:** No se puede conectar a MySQL

**Soluciones:**
1. Verifica que MySQL está ejecutándose
2. Comprueba las credenciales en `config.py`
3. Asegúrate de que la base de datos existe

### Error: "ModuleNotFoundError: No module named 'mysql'"

**Solución:**
```bash
pip install -r requirements.txt
```

### Error: "TemplateNotFound"

**Solución:** Verifica que los archivos HTML están en `app/templates/`

### La aplicación no inicia

**Soluciones:**
1. Verifica que el entorno virtual está activado
2. Ejecuta `pip install -r requirements.txt` nuevamente
3. Revisa los permisos de carpetas
4. Comprueba que el puerto 5000 está disponible

## 🔒 Seguridad

Para producción, recuerda:

1. **Cambiar SECRET_KEY** en `config.py`
2. **Usar variables de entorno** para credenciales
3. **Implementar autenticación**
4. **Validar todos los inputs** del usuario
5. **Usar HTTPS** en lugar de HTTP
6. **Configurar CORS** si es necesario
7. **Implementar Rate Limiting**

## 📚 Recursos Adicionales

- [Documentación Flask](https://flask.palletsprojects.com/)
- [MySQL Documentation](https://dev.mysql.com/doc/)
- [Python PEP 8 Style Guide](https://pep8.org/)

## 👥 Contribuciones

Las contribuciones son bienvenidas. Para cambios mayores:

1. Fork el repositorio
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📄 Licencia

Este proyecto está bajo la licencia MIT. Ver el archivo `LICENSE` para más detalles.

## ✨ Autor

Desarrollado como parte de un proyecto educativo de Ingeniería en Computación.

---

**¡Gracias por usar este proyecto! Si tienes preguntas, abre un issue o contacta al autor.**

### 🚀 ¡A codificar!

