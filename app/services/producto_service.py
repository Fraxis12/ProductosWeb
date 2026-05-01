from app.repository.producto_repository import ProductoRepository
from app.models.producto import Producto

class ProductoService:
    """Servicio de lógica de negocio para productos"""
    
    def __init__(self):
        self.repository = ProductoRepository()
    
    def obtener_todos_productos(self):
        """Obtener lista de todos los productos"""
        try:
            return self.repository.obtener_todos()
        except Exception as e:
            print(f"Error en servicio al obtener productos: {e}")
            raise
    
    def obtener_producto_por_id(self, producto_id):
        """Obtener un producto específico por ID"""
        try:
            if not isinstance(producto_id, int) or producto_id <= 0:
                raise ValueError("ID de producto inválido")
            return self.repository.obtener_por_id(producto_id)
        except ValueError as e:
            print(f"Error de validación: {e}")
            raise
        except Exception as e:
            print(f"Error en servicio: {e}")
            raise
    
    def crear_producto(self, nombre, descripcion, precio, stock):
        """Crear un nuevo producto con validación"""
        try:
            # Validaciones
            if not nombre or len(nombre.strip()) == 0:
                raise ValueError("El nombre del producto no puede estar vacío")
            
            if len(nombre) > 100:
                raise ValueError("El nombre no puede exceder 100 caracteres")
            
            try:
                precio = float(precio)
                if precio < 0:
                    raise ValueError("El precio no puede ser negativo")
            except (ValueError, TypeError):
                raise ValueError("El precio debe ser un número válido")
            
            try:
                stock = int(stock)
                if stock < 0:
                    raise ValueError("El stock no puede ser negativo")
            except (ValueError, TypeError):
                raise ValueError("El stock debe ser un número entero válido")
            
            # Crear producto
            producto = Producto(
                nombre=nombre.strip(),
                descripcion=descripcion.strip() if descripcion else '',
                precio=precio,
                stock=stock
            )
            
            nuevo_id = self.repository.crear(producto)
            producto.id = nuevo_id
            return producto
            
        except ValueError as e:
            print(f"Error de validación: {e}")
            raise
        except Exception as e:
            print(f"Error al crear producto: {e}")
            raise
    
    def actualizar_producto(self, producto_id, nombre, descripcion, precio, stock):
        """Actualizar un producto existente"""
        try:
            # Validar ID
            if not isinstance(producto_id, int) or producto_id <= 0:
                raise ValueError("ID de producto inválido")
            
            # Verificar que existe
            producto_existente = self.repository.obtener_por_id(producto_id)
            if not producto_existente:
                raise ValueError(f"Producto con ID {producto_id} no encontrado")
            
            # Validaciones
            if not nombre or len(nombre.strip()) == 0:
                raise ValueError("El nombre del producto no puede estar vacío")
            
            if len(nombre) > 100:
                raise ValueError("El nombre no puede exceder 100 caracteres")
            
            try:
                precio = float(precio)
                if precio < 0:
                    raise ValueError("El precio no puede ser negativo")
            except (ValueError, TypeError):
                raise ValueError("El precio debe ser un número válido")
            
            try:
                stock = int(stock)
                if stock < 0:
                    raise ValueError("El stock no puede ser negativo")
            except (ValueError, TypeError):
                raise ValueError("El stock debe ser un número entero válido")
            
            # Actualizar producto
            producto = Producto(
                id=producto_id,
                nombre=nombre.strip(),
                descripcion=descripcion.strip() if descripcion else '',
                precio=precio,
                stock=stock
            )
            
            self.repository.actualizar(producto)
            return producto
            
        except ValueError as e:
            print(f"Error de validación: {e}")
            raise
        except Exception as e:
            print(f"Error al actualizar producto: {e}")
            raise
    
    def eliminar_producto(self, producto_id):
        """Eliminar un producto"""
        try:
            if not isinstance(producto_id, int) or producto_id <= 0:
                raise ValueError("ID de producto inválido")
            
            # Verificar que existe
            producto = self.repository.obtener_por_id(producto_id)
            if not producto:
                raise ValueError(f"Producto con ID {producto_id} no encontrado")
            
            return self.repository.eliminar(producto_id)
            
        except ValueError as e:
            print(f"Error de validación: {e}")
            raise
        except Exception as e:
            print(f"Error al eliminar producto: {e}")
            raise
    
    def inicializar_base_datos(self):
        """Inicializar la base de datos"""
        try:
            self.repository.crear_base_datos()
            self.repository.crear_tabla()
        except Exception as e:
            print(f"Error al inicializar BD: {e}")
            raise
