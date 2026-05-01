from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from app.services.producto_service import ProductoService

producto_bp = Blueprint('producto', __name__)
producto_service = ProductoService()

@producto_bp.route('/')
def index():
    """Página de inicio - listado de productos"""
    try:
        productos = producto_service.obtener_todos_productos()
        return render_template('index.html', productos=productos)
    except Exception as e:
        flash(f"Error al cargar productos: {str(e)}", "error")
        return render_template('index.html', productos=[])

@producto_bp.route('/crear', methods=['GET', 'POST'])
def crear():
    """Formulario de creación de producto"""
    if request.method == 'POST':
        try:
            nombre = request.form.get('nombre', '').strip()
            descripcion = request.form.get('descripcion', '').strip()
            precio = request.form.get('precio', '0')
            stock = request.form.get('stock', '0')
            
            producto = producto_service.crear_producto(nombre, descripcion, precio, stock)
            flash(f"Producto '{producto.nombre}' creado exitosamente", "success")
            return redirect(url_for('producto.index'))
            
        except ValueError as e:
            flash(f"Error de validación: {str(e)}", "error")
            return render_template('crear.html', form_data=request.form)
        except Exception as e:
            flash(f"Error al crear producto: {str(e)}", "error")
            return render_template('crear.html', form_data=request.form)
    
    return render_template('crear.html')

@producto_bp.route('/editar/<int:producto_id>', methods=['GET', 'POST'])
def editar(producto_id):
    """Formulario de edición de producto"""
    try:
        producto = producto_service.obtener_producto_por_id(producto_id)
        
        if not producto:
            flash("Producto no encontrado", "error")
            return redirect(url_for('producto.index'))
        
        if request.method == 'POST':
            try:
                nombre = request.form.get('nombre', '').strip()
                descripcion = request.form.get('descripcion', '').strip()
                precio = request.form.get('precio', '0')
                stock = request.form.get('stock', '0')
                
                producto = producto_service.actualizar_producto(
                    producto_id, nombre, descripcion, precio, stock
                )
                flash(f"Producto '{producto.nombre}' actualizado exitosamente", "success")
                return redirect(url_for('producto.index'))
                
            except ValueError as e:
                flash(f"Error de validación: {str(e)}", "error")
                producto = producto_service.obtener_producto_por_id(producto_id)
                return render_template('editar.html', producto=producto, form_data=request.form)
            except Exception as e:
                flash(f"Error al actualizar producto: {str(e)}", "error")
                return render_template('editar.html', producto=producto, form_data=request.form)
        
        return render_template('editar.html', producto=producto)
        
    except Exception as e:
        flash(f"Error: {str(e)}", "error")
        return redirect(url_for('producto.index'))

@producto_bp.route('/ver/<int:producto_id>')
def ver(producto_id):
    """Ver detalles de un producto"""
    try:
        producto = producto_service.obtener_producto_por_id(producto_id)
        
        if not producto:
            flash("Producto no encontrado", "error")
            return redirect(url_for('producto.index'))
        
        return render_template('ver.html', producto=producto)
        
    except Exception as e:
        flash(f"Error: {str(e)}", "error")
        return redirect(url_for('producto.index'))

@producto_bp.route('/eliminar/<int:producto_id>', methods=['POST'])
def eliminar(producto_id):
    """Eliminar un producto"""
    try:
        producto = producto_service.obtener_producto_por_id(producto_id)
        
        if not producto:
            flash("Producto no encontrado", "error")
            return redirect(url_for('producto.index'))
        
        nombre_producto = producto.nombre
        
        if producto_service.eliminar_producto(producto_id):
            flash(f"Producto '{nombre_producto}' eliminado exitosamente", "success")
        else:
            flash("No se pudo eliminar el producto", "error")
        
        return redirect(url_for('producto.index'))
        
    except Exception as e:
        flash(f"Error al eliminar producto: {str(e)}", "error")
        return redirect(url_for('producto.index'))

@producto_bp.route('/api/productos')
def api_productos():
    """API para obtener productos en JSON"""
    try:
        productos = producto_service.obtener_todos_productos()
        return jsonify([p.to_dict() for p in productos])
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@producto_bp.route('/api/producto/<int:producto_id>')
def api_producto(producto_id):
    """API para obtener un producto en JSON"""
    try:
        producto = producto_service.obtener_producto_por_id(producto_id)
        if producto:
            return jsonify(producto.to_dict())
        return jsonify({'error': 'Producto no encontrado'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500