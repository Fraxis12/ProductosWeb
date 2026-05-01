import mysql.connector
from mysql.connector import Error
from app.models.producto import Producto
from config import Config

class ProductoRepository:
    """Repositorio para operaciones con productos en la BD"""
    
    def __init__(self):
        self.db_config = {
            'host': Config.MYSQL_HOST,
            'user': Config.MYSQL_USER,
            'password': Config.MYSQL_PASSWORD,
            'database': Config.MYSQL_DB
        }
    
    def _get_connection(self):
        """Obtener conexión a la BD"""
        try:
            connection = mysql.connector.connect(**self.db_config)
            return connection
        except Error as e:
            print(f"Error al conectar a la BD: {e}")
            raise
    
    def crear_tabla(self):
        """Crear tabla de productos si no existe"""
        try:
            connection = self._get_connection()
            cursor = connection.cursor()
            
            sql = """
            CREATE TABLE IF NOT EXISTS productos (
                id INT AUTO_INCREMENT PRIMARY KEY,
                nombre VARCHAR(100) NOT NULL,
                descripcion TEXT,
                precio DECIMAL(10, 2) NOT NULL,
                stock INT NOT NULL DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
            )
            """
            cursor.execute(sql)
            connection.commit()
            print("Tabla 'productos' creada exitosamente")
            
        except Error as e:
            print(f"Error al crear tabla: {e}")
            raise
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()
    
    def crear_base_datos(self):
        """Crear base de datos si no existe"""
        try:
            connection = mysql.connector.connect(
                host=Config.MYSQL_HOST,
                user=Config.MYSQL_USER,
                password=Config.MYSQL_PASSWORD
            )
            cursor = connection.cursor()
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS {Config.MYSQL_DB}")
            connection.commit()
            print(f"Base de datos '{Config.MYSQL_DB}' creada exitosamente")
            
        except Error as e:
            print(f"Error al crear BD: {e}")
            raise
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()
    
    def obtener_todos(self):
        """Obtener todos los productos"""
        try:
            connection = self._get_connection()
            cursor = connection.cursor(dictionary=True)
            
            cursor.execute("SELECT * FROM productos")
            productos = cursor.fetchall()
            
            return [self._mapear_producto(row) for row in productos]
            
        except Error as e:
            print(f"Error al obtener productos: {e}")
            raise
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()
    
    def obtener_por_id(self, producto_id):
        """Obtener producto por ID"""
        try:
            connection = self._get_connection()
            cursor = connection.cursor(dictionary=True)
            
            cursor.execute("SELECT * FROM productos WHERE id = %s", (producto_id,))
            producto = cursor.fetchone()
            
            return self._mapear_producto(producto) if producto else None
            
        except Error as e:
            print(f"Error al obtener producto: {e}")
            raise
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()
    
    def crear(self, producto):
        """Crear nuevo producto"""
        try:
            connection = self._get_connection()
            cursor = connection.cursor()
            
            sql = """
            INSERT INTO productos (nombre, descripcion, precio, stock)
            VALUES (%s, %s, %s, %s)
            """
            cursor.execute(sql, (
                producto.nombre,
                producto.descripcion,
                producto.precio,
                producto.stock
            ))
            connection.commit()
            
            return cursor.lastrowid
            
        except Error as e:
            print(f"Error al crear producto: {e}")
            raise
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()
    
    def actualizar(self, producto):
        """Actualizar producto existente"""
        try:
            connection = self._get_connection()
            cursor = connection.cursor()
            
            sql = """
            UPDATE productos 
            SET nombre = %s, descripcion = %s, precio = %s, stock = %s
            WHERE id = %s
            """
            cursor.execute(sql, (
                producto.nombre,
                producto.descripcion,
                producto.precio,
                producto.stock,
                producto.id
            ))
            connection.commit()
            
            return cursor.rowcount > 0
            
        except Error as e:
            print(f"Error al actualizar producto: {e}")
            raise
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()
    
    def eliminar(self, producto_id):
        """Eliminar producto"""
        try:
            connection = self._get_connection()
            cursor = connection.cursor()
            
            cursor.execute("DELETE FROM productos WHERE id = %s", (producto_id,))
            connection.commit()
            
            return cursor.rowcount > 0
            
        except Error as e:
            print(f"Error al eliminar producto: {e}")
            raise
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()
    
    def _mapear_producto(self, row):
        """Mapear fila de BD a objeto Producto"""
        if not row:
            return None
        return Producto(
            id=row.get('id'),
            nombre=row.get('nombre'),
            descripcion=row.get('descripcion'),
            precio=row.get('precio'),
            stock=row.get('stock')
        )
