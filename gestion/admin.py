from django.contrib import admin
from .models import Categoria, Etiqueta, Producto, DetalleProducto

# Configuración para el modelo Categoria
@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'descripcion')
    search_fields = ('nombre',)

# Configuración para el modelo Etiqueta
@admin.register(Etiqueta)
class EtiquetaAdmin(admin.ModelAdmin):
    list_display = ('nombre',)

# Configuración Avanzada para Producto
@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'precio', 'stock', 'categoria') # Columnas visibles
    list_filter = ('categoria', 'etiquetas') # Filtros laterales
    search_fields = ('nombre', 'descripcion') # Barra de búsqueda
    ordering = ('nombre',) # Orden por defecto

# Configuración para DetalleProducto
@admin.register(DetalleProducto)
class DetalleProductoAdmin(admin.ModelAdmin):
    list_display = ('producto', 'peso', 'dimensiones')