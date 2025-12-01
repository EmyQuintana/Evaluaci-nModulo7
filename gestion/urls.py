from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),

    # Productos
    path('productos/', views.ProductoListView.as_view(), name='lista_productos'),
    path('productos/crear/', views.ProductoCreateView.as_view(), name='crear_producto'),
    path('productos/<int:id>/', views.ProductoDetailView.as_view(), name='detalle_producto'),
    path('productos/<int:id>/editar/', views.ProductoUpdateView.as_view(), name='editar_producto'),
    path('productos/<int:id>/eliminar/', views.ProductoDeleteView.as_view(), name='eliminar_producto'),
    path('productos/caros/', views.productos_caros, name='productos_caros'), # Nueva ruta SQL

    # Categorías
    path('categorias/', views.CategoriaListView.as_view(), name='lista_categorias'),
    path('categorias/crear/', views.CategoriaCreateView.as_view(), name='crear_categoria'),
    path('categorias/<int:id>/editar/', views.CategoriaUpdateView.as_view(), name='editar_categoria'),
    path('categorias/<int:id>/eliminar/', views.CategoriaDeleteView.as_view(), name='eliminar_categoria'),

    # Etiquetas
    path('etiquetas/', views.EtiquetaListView.as_view(), name='lista_etiquetas'),
    path('etiquetas/crear/', views.EtiquetaCreateView.as_view(), name='crear_etiqueta'),
    path('etiquetas/<int:id>/editar/', views.EtiquetaUpdateView.as_view(), name='editar_etiqueta'),
    path('etiquetas/<int:id>/eliminar/', views.EtiquetaDeleteView.as_view(), name='eliminar_etiqueta'),
]
