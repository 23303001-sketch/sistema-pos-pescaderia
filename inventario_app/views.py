from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db import transaction
import json
from .models import Producto

# ============================================
# 🔐 AUTENTICACIÓN (Login / Logout)
# ============================================

def login_view(request):
    """Vista para iniciar sesión"""
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f'¡Bienvenido {username}!')
            return redirect('dashboard')
        else:
            messages.error(request, 'Usuario o contraseña incorrectos')
    return render(request, 'inventario/login.html')

def logout_view(request):
    """Vista para cerrar sesión"""
    logout(request)
    messages.success(request, '¡Sesión cerrada exitosamente!')
    return redirect('login')

@login_required
def dashboard(request):
    """Panel principal después del login"""
    return render(request, 'inventario/dashboard.html')

# ============================================
# 📦 PRODUCTOS (CRUD)
# ============================================

@login_required
def lista_inventario(request):
    """Lista de productos (vista original)"""
    productos = Producto.objects.all()
    bajo_stock = Producto.objects.filter(stock_kg__lt=15)
    total_productos = productos.count()
    
    context = {
        'productos': productos,
        'bajo_stock': bajo_stock,
        'total_productos': total_productos,
    }
    return render(request, 'inventario/lista.html', context)

@login_required
def producto_list(request):
    """Lista de productos para CRUD"""
    productos = Producto.objects.all()
    return render(request, 'inventario/producto_list.html', {'productos': productos})

@login_required
def producto_create(request):
    """Crear un nuevo producto"""
    if request.method == 'POST':
        producto = Producto.objects.create(
            nombre=request.POST.get('nombre'),
            categoria=request.POST.get('categoria'),
            precio_por_kg=request.POST.get('precio_por_kg'),
            stock_kg=request.POST.get('stock_kg'),
            proveedor=request.POST.get('proveedor'),
            fecha_ingreso=request.POST.get('fecha_ingreso'),
            fecha_caducidad=request.POST.get('fecha_caducidad')
        )
        messages.success(request, f'Producto "{producto.nombre}" creado exitosamente')
        return redirect('producto_list')
    return render(request, 'inventario/producto_form.html', {'titulo': 'Crear Producto'})

@login_required
def producto_edit(request, id):
    """Editar un producto existente"""
    producto = get_object_or_404(Producto, id=id)
    if request.method == 'POST':
        producto.nombre = request.POST.get('nombre')
        producto.categoria = request.POST.get('categoria')
        producto.precio_por_kg = request.POST.get('precio_por_kg')
        producto.stock_kg = request.POST.get('stock_kg')
        producto.proveedor = request.POST.get('proveedor')
        producto.fecha_ingreso = request.POST.get('fecha_ingreso')
        producto.fecha_caducidad = request.POST.get('fecha_caducidad')
        producto.save()
        messages.success(request, f'Producto "{producto.nombre}" actualizado')
        return redirect('producto_list')
    return render(request, 'inventario/producto_form.html', {
        'producto': producto, 
        'titulo': 'Editar Producto'
    })

@login_required
def producto_delete(request, id):
    """Eliminar un producto"""
    producto = get_object_or_404(Producto, id=id)
    if request.method == 'POST':
        nombre = producto.nombre
        producto.delete()
        messages.success(request, f'Producto "{nombre}" eliminado')
        return redirect('producto_list')
    return render(request, 'inventario/producto_confirm_delete.html', {'producto': producto})

# ============================================
# 👥 USUARIOS (CRUD)
# ============================================

@login_required
def usuario_list(request):
    """Lista de usuarios registrados"""
    usuarios = User.objects.all()
    return render(request, 'inventario/usuario_list.html', {'usuarios': usuarios})

@login_required
def usuario_create(request):
    """Crear un nuevo usuario"""
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        email = request.POST.get('email', '')
        
        if User.objects.filter(username=username).exists():
            messages.error(request, 'El nombre de usuario ya existe')
        else:
            user = User.objects.create_user(
                username=username, 
                password=password, 
                email=email
            )
            messages.success(request, f'Usuario "{username}" creado exitosamente')
            return redirect('usuario_list')
    return render(request, 'inventario/usuario_form.html', {'titulo': 'Crear Usuario'})

@login_required
def usuario_edit(request, id):
    """Editar un usuario existente"""
    usuario = get_object_or_404(User, id=id)
    if request.method == 'POST':
        usuario.username = request.POST.get('username')
        usuario.email = request.POST.get('email', '')
        if request.POST.get('password'):
            usuario.set_password(request.POST.get('password'))
        usuario.save()
        messages.success(request, f'Usuario "{usuario.username}" actualizado')
        return redirect('usuario_list')
    return render(request, 'inventario/usuario_form.html', {
        'usuario': usuario, 
        'titulo': 'Editar Usuario'
    })

@login_required
def usuario_delete(request, id):
    """Eliminar un usuario"""
    usuario = get_object_or_404(User, id=id)
    if request.method == 'POST':
        username = usuario.username
        usuario.delete()
        messages.success(request, f'Usuario "{username}" eliminado')
        return redirect('usuario_list')
    return render(request, 'inventario/usuario_confirm_delete.html', {'usuario': usuario})

# ============================================
# 📊 INVENTARIO (Vista especial)
# ============================================

@login_required
def inventario_list(request):
    """Vista de inventario con alertas de bajo stock"""
    productos = Producto.objects.all()
    bajo_stock = Producto.objects.filter(stock_kg__lt=15)
    total_productos = productos.count()
    
    context = {
        'productos': productos,
        'bajo_stock': bajo_stock,
        'total_productos': total_productos,
    }
    return render(request, 'inventario/inventario_list.html', context)

# ============================================
# 💰 PUNTO DE VENTA (POS)
# ============================================

@login_required
def pos_venta(request):
    """Punto de Venta - Interfaz para hacer ventas"""
    productos = Producto.objects.all()
    context = {
        'productos': productos,
    }
    return render(request, 'inventario/pos.html', context)

@login_required
def buscar_productos(request):
    """API para buscar productos (AJAX)"""
    query = request.GET.get('q', '')
    if query:
        productos = Producto.objects.filter(nombre__icontains=query)[:10]
    else:
        productos = Producto.objects.all()[:10]
    
    data = []
    for p in productos:
        data.append({
            'id': p.id,
            'nombre': p.nombre,
            'precio': float(p.precio_por_kg),
            'stock': float(p.stock_kg)
        })
    return JsonResponse(data, safe=False)

@login_required
def procesar_venta(request):
    """Procesa la venta y actualiza el inventario"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            carrito = data.get('carrito', [])
            
            if not carrito:
                return JsonResponse({'error': 'Carrito vacío'}, status=400)
            
            # Aquí iría la lógica de procesar venta
            # Por ahora solo confirmamos que llegó
            return JsonResponse({'mensaje': 'Venta procesada exitosamente'})
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)
    
    return JsonResponse({'error': 'Método no permitido'}, status=405)

# ============================================
# 📋 VENTAS (CRUD - Listar y ver detalles)
# ============================================

@login_required
def venta_list(request):
    """Lista de ventas realizadas"""
    # Como no tenemos el modelo Venta aún, mostramos un mensaje
    messages.info(request, 'Las ventas se guardarán aquí cuando implementes el modelo Venta')
    return render(request, 'inventario/venta_list.html', {'ventas': []})

@login_required
def venta_detail(request, id):
    """Detalle de una venta específica"""
    # Temporalmente redirige a la lista
    messages.info(request, 'Detalle de venta - Próximamente')
    return redirect('venta_list')

# ============================================
# 📊 API PARA DASHBOARD
# ============================================

@login_required
def dashboard_data(request):
    """API para obtener datos del dashboard"""
    total_productos = Producto.objects.count()
    total_usuarios = User.objects.count()
    bajo_stock = Producto.objects.filter(stock_kg__lt=15).count()
    
    data = {
        'total_productos': total_productos,
        'total_inventario': bajo_stock,
        'total_ventas': 0,  # Cuando implementes Ventas
        'total_usuarios': total_usuarios,
    }
    return JsonResponse(data)