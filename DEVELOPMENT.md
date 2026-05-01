# Guía de Desarrollo - Aplicación de Gestión de Productos

## 🛠️ Configuración del Entorno de Desarrollo

### 1. Clonar el repositorio
```bash
git clone <url>
cd mvc03
```

### 2. Crear entorno virtual
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 4. Configurar variables de entorno
```bash
# Copiar .env.example a .env
cp .env.example .env

# Editar .env con tus credenciales
nano .env  # o usa tu editor favorito
```

## 🗄️ Inicializar Base de Datos

### Primera vez
```bash
# Inicializar tablas
python init_db.py

# Opcional: Insertar datos de ejemplo
python seed_data.py
```

## 🚀 Ejecutar la Aplicación

```bash
# Asegúrate de activar el entorno virtual
python app.py
```

La aplicación estará disponible en: http://localhost:5000

## 📝 Estructura de Código

### Añadir una nueva funcionalidad

1. **Crear el modelo** en `app/models/`
2. **Crear el repositorio** en `app/repository/`
3. **Crear el servicio** en `app/services/`
4. **Crear el controlador** en `app/controllers/`
5. **Crear las vistas** en `app/templates/`

### Ejemplo: Agregar campo "categoría" a productos

1. Editar `app/models/producto.py`:
```python
def __init__(self, id=None, nombre='', descripcion='', precio=0.0, stock=0, categoria=''):
    # ... código existente ...
    self.categoria = categoria
```

2. Actualizar tabla en base de datos:
```sql
ALTER TABLE productos ADD COLUMN categoria VARCHAR(50);
```

3. Actualizar `producto_repository.py` con la nueva columna

4. Actualizar los formularios HTML

## 🧪 Testing

### Probar endpoints manualmente
```bash
# Listar productos
curl http://localhost:5000/api/productos

# Ver producto específico
curl http://localhost:5000/api/producto/1

# Crear producto
curl -X POST http://localhost:5000/crear \
  -d "nombre=Test&precio=99.99&stock=5"
```

## 🐛 Debug

### Habilitar modo debug
Edita `app.py` y asegúrate de que:
```python
app.run(debug=True)
```

### Ver logs
```bash
# Los logs aparecerán en la consola cuando ejecutes app.py
```

### Debugger interactivo
Añade en tu código:
```python
from flask import session
print(f"Debug: {variable_aqui}")
```

## 📦 Agregar nuevas dependencias

```bash
# Instalar paquete
pip install nombre-paquete

# Actualizar requirements.txt
pip freeze > requirements.txt
```

## 🔐 Consideraciones de Seguridad

1. **Cambiar SECRET_KEY** antes de producción
2. **Validar todos los inputs** del usuario
3. **Usar prepared statements** (ya implementado)
4. **HTTPS** en producción
5. **Autenticación y autorización**
6. **Rate limiting**

## 📚 Convenciones de Código

### Nombres
- **Clases:** PascalCase (ProductoService)
- **Funciones:** snake_case (obtener_producto)
- **Constantes:** UPPER_SNAKE_CASE (MAX_PRODUCTOS)
- **Archivos:** snake_case (producto_service.py)

### Documentación
```python
def mi_funcion(parametro):
    """Descripción breve de la función"""
    # Comentarios para lógica compleja
    resultado = operacion(parametro)
    return resultado
```

### Formateo
- Usar 4 espacios para indentación
- Máximo 100 caracteres por línea
- Dos líneas en blanco entre funciones de clase

## 🚀 Deployment

### Preparar para producción

1. Crear archivo `config_production.py`
2. Cambiar SECRET_KEY
3. Usar base de datos remota (RDS, etc)
4. Usar servidor WSGI (Gunicorn)
5. Configurar SSL/HTTPS
6. Implementar logging

### Ejemplo con Gunicorn
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

## 📖 Recursos Útiles

- Flask: https://flask.palletsprojects.com/
- MySQL: https://dev.mysql.com/doc/
- SQLAlchemy (ORM alternativo): https://www.sqlalchemy.org/

## 💡 Tips de Productividad

1. Usa `.env` para variables sensibles
2. Usa herramientas como Postman para probar APIs
3. Implementa logging completo
4. Usa un formatter como Black
5. Usa un linter como Pylint o Flake8

## 📞 Soporte

Si encuentras problemas:
1. Revisa los logs en la consola
2. Verifica la conexión a MySQL
3. Comprueba las credenciales
4. Abre un issue en GitHub

---

¡Happy coding! 🎉
