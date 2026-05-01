class Producto:
    """Modelo de Producto"""
    
    def __init__(self, id=None, nombre='', descripcion='', precio=0.0, stock=0):
        self.id = id
        self.nombre = nombre
        self.descripcion = descripcion
        self.precio = precio
        self.stock = stock
    
    def to_dict(self):
        """Convertir producto a diccionario"""
        return {
            'id': self.id,
            'nombre': self.nombre,
            'descripcion': self.descripcion,
            'precio': float(self.precio),
            'stock': int(self.stock)
        }
    
    def __repr__(self):
        return f"<Producto(id={self.id}, nombre='{self.nombre}', precio={self.precio})>"
