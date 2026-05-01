# 🚀 INICIO RÁPIDO - GESTIÓN DE PRODUCTOS

## 5 MINUTOS PARA TENER LA APP FUNCIONANDO

### 1. Copia y ejecuta ESTOS COMANDOS en orden:

#### PASO 1: Crear entorno virtual
```bash
cd /home/francis/Francis/Cursos/icc/semana6/mvc03
python -m venv venv
```

#### PASO 2: Activar entorno virtual
**En Windows:**
```bash
venv\Scripts\activate
```

**En macOS/Linux:**
```bash
source venv/bin/activate
```

#### PASO 3: Instalar dependencias
```bash
```

#### PASO 4: Configurar MySQL
Abre MySQL y ejecuta ESTO:
```sql
CREATE DATABASE productos_db;
CREATE USER 'usuario'@'localhost' IDENTIFIED BY 'contraseña123';
GRANT ALL PRIVILEGES ON productos_db.* TO 'usuario'@'localhost';
FLUSH PRIVILEGES;
```

#### PASO 5: Inicializar base de datos
```bash
python init_db.py
python seed_data.py
```

#### PASO 6: ¡Ejecutar la aplicación!
```bash
python app.py
```

### 2. Abre tu navegador en:
```
http://localhost:5000
```

---

## 📱 Interfaz Lista

- ✅ Crear productos
- ✅ Listar productos
- ✅ Ver detalles
- ✅ Editar productos
- ✅ Eliminar productos
- ✅ Diseño moderno y responsivo
- ✅ 5 productos de ejemplo ya insertados

---

## ⚙️ CONFIGURACIÓN PERSONALIZADA

Si necesitas cambiar la contraseña de MySQL:

1. Abre `config.py`
2. Encuentra esta sección:
```python
MYSQL_HOST = 'localhost'
MYSQL_USER = 'usuario'
MYSQL_PASSWORD = 'contraseña123'
MYSQL_DB = 'productos_db'
```

3. Cambia los valores con TUS credenciales
4. Guarda el archivo
5. ¡Listo!

---

## 🆘 Si algo no funciona:

### "Error: mysql.connector"
```bash
pip install -r requirements.txt
```

### "Error: No module named 'flask'"
```bash
pip install flask
```

### "MySQL Connection Error"
- ✓ Verifica que MySQL está ejecutándose
- ✓ Comprueba las credenciales en config.py
- ✓ Verifica que la BD existe

### "Port 5000 already in use"
Cambia el puerto en app.py:
```python
app.run(port=5001)  # O cualquier número
```

---

## 📖 Para más detalles:

- Lee `README.md` para instalación detallada
- Lee `DEVELOPMENT.md` para desarrollo
- Lee `ESTRUCTURA.txt` para ver qué archivos se crearon

---

## 🎉 ¡Listo! Tu aplicación MVC está funcionando

**Tabla de Productos:**
- ID (automático)
- Nombre
- Descripción
- Precio
- Stock

**API REST disponible en:**
- GET `/api/productos` - Listar todos (JSON)
- GET `/api/producto/1` - Ver uno (JSON)

**¡Que disfrutes el desarrollo!** 🚀

