from django.contrib import admin
from django.urls import path
from inventario_app import views

urlpatterns = [
    # Admin
    path('admin/', admin.site.urls),
    
    # Login / Logout
    path('', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    
    # Productos
    path('productos/', views.producto_list, name='producto_list'),
    path('productos/nuevo/', views.producto_create, name='producto_create'),
    path('productos/editar/<int:id>/', views.producto_edit, name='producto_edit'),
    path('productos/eliminar/<int:id>/', views.producto_delete, name='producto_delete'),
    
    # Usuarios
    path('usuarios/', views.usuario_list, name='usuario_list'),
    path('usuarios/nuevo/', views.usuario_create, name='usuario_create'),
    path('usuarios/editar/<int:id>/', views.usuario_edit, name='usuario_edit'),
    path('usuarios/eliminar/<int:id>/', views.usuario_delete, name='usuario_delete'),
    
    # Inventario
    path('inventario/', views.inventario_list, name='inventario_list'),
    
    # POS
    path('pos/', views.pos_venta, name='pos_venta'),
    path('buscar-productos/', views.buscar_productos, name='buscar_productos'),
    path('procesar-venta/', views.procesar_venta, name='procesar_venta'),
    
    # Ventas
    path('ventas/', views.venta_list, name='venta_list'),
    path('ventas/<int:id>/', views.venta_detail, name='venta_detail'),
    
    # API
    path('api/dashboard-data/', views.dashboard_data, name='dashboard_data'),
]