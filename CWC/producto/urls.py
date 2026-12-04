from django.urls import path
from . import views

urlpatterns = [
    # Vistas públicas
    path('', views.inicio, name='inicio'),
    path('catalogo/', views.catalogo, name='catalogo'),

    # Gestión de Categorías (panel interno)
    path('categorias/', views.lista_categorias, name='lista_categorias'),
    path('categorias/editar/<int:pk>/', views.editar_categoria, name='editar_categoria'),
    path('categorias/eliminar/<int:pk>/', views.eliminar_categoria, name='eliminar_categoria'),

    # Gestión de Productos (panel interno)
    path('productos/', views.lista_productos, name='lista_productos'),
    path('productos/agregar/', views.agregar_producto, name='agregar_producto'),
    path('productos/editar/<int:pk>/', views.editar_producto, name='editar_producto'),
    path('productos/eliminar/<int:pk>/', views.eliminar_producto, name='eliminar_producto'),
]
