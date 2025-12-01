from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.db.models import Q
from django.http import HttpResponseRedirect
from .models import Producto, Categoria, Etiqueta, DetalleProducto
from .forms import ProductoForm, DetalleProductoForm, CategoriaForm, EtiquetaForm
from django.db.models import Count, Avg
from .models import Producto, Categoria

# --- Página de Inicio ---

def index(request):
    # 1. Uso de filter() y count(): Total de productos
    total_productos = Producto.objects.count()

    # 2. Uso de exclude(): Productos que NO tienen stock 0 (es decir, tienen stock)
    productos_con_stock = Producto.objects.exclude(stock=0).count()

    # 3. Uso de Annotate(): Contar cuántos productos hay por categoría
    # Esto agrega un campo virtual 'num_productos' a cada objeto categoría
    categorias_stats = Categoria.objects.annotate(num_productos=Count('productos'))

    context = {
        'total_productos': total_productos,
        'productos_con_stock': productos_con_stock,
        'categorias_stats': categorias_stats,
    }
    return render(request, 'gestion/index.html', context)

# --- Gestión de Productos (CBV Complejas) ---

class ProductoListView(ListView):
    model = Producto
    template_name = 'gestion/productos/lista.html'
    context_object_name = 'productos'

    def get_queryset(self):
        queryset = super().get_queryset()
        query = self.request.GET.get('q')
        if query:
            # Búsqueda avanzada por nombre de producto O nombre de categoría
            queryset = queryset.filter(
                Q(nombre__icontains=query) |
                Q(categoria__nombre__icontains=query)
            ).distinct()
        return queryset

class ProductoCreateView(CreateView):
    model = Producto
    form_class = ProductoForm
    template_name = 'gestion/productos/crear.html'
    success_url = reverse_lazy('lista_productos')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.POST:
            context['detalle_form'] = DetalleProductoForm(self.request.POST)
        else:
            context['detalle_form'] = DetalleProductoForm()
        return context

    def form_valid(self, form):
        context = self.get_context_data()
        detalle_form = context['detalle_form']
        
        if detalle_form.is_valid():
            # 1. Guardar detalle primero
            detalle = detalle_form.save()
            
            # 2. Guardar producto pero no commit para asignar detalle
            self.object = form.save(commit=False)
            self.object.detalle = detalle
            self.object.save()
            
            # 3. Manejo de Etiquetas (texto a objetos)
            etiquetas_str = form.cleaned_data.get('etiquetas_input', '')
            if etiquetas_str:
                names = [n.strip() for n in etiquetas_str.split(',') if n.strip()]
                for name in names:
                    tag, created = Etiqueta.objects.get_or_create(nombre=name)
                    self.object.etiquetas.add(tag)
            
            return HttpResponseRedirect(self.get_success_url())
        else:
            return self.render_to_response(self.get_context_data(form=form))

class ProductoDetailView(DetailView):
    model = Producto
    template_name = 'gestion/productos/detalle.html'
    context_object_name = 'producto'
    pk_url_kwarg = 'id'

class ProductoUpdateView(UpdateView):
    model = Producto
    form_class = ProductoForm
    template_name = 'gestion/productos/editar.html'
    success_url = reverse_lazy('lista_productos')
    pk_url_kwarg = 'id'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.POST:
            context['detalle_form'] = DetalleProductoForm(self.request.POST, instance=self.object.detalle)
        else:
            # Si no tiene detalle, crear form vacío, sino cargar instancia
            context['detalle_form'] = DetalleProductoForm(instance=self.object.detalle)
        return context

    def form_valid(self, form):
        context = self.get_context_data()
        detalle_form = context['detalle_form']

        if detalle_form.is_valid():
            detalle = detalle_form.save()
            self.object = form.save(commit=False)
            self.object.detalle = detalle
            self.object.save()

            # Actualizar etiquetas: Limpiar y re-asignar
            self.object.etiquetas.clear()
            etiquetas_str = form.cleaned_data.get('etiquetas_input', '')
            if etiquetas_str:
                names = [n.strip() for n in etiquetas_str.split(',') if n.strip()]
                for name in names:
                    tag, created = Etiqueta.objects.get_or_create(nombre=name)
                    self.object.etiquetas.add(tag)

            return HttpResponseRedirect(self.get_success_url())
        else:
            return self.render_to_response(self.get_context_data(form=form))

class ProductoDeleteView(DeleteView):
    model = Producto
    template_name = 'gestion/productos/eliminar.html'
    success_url = reverse_lazy('lista_productos')
    pk_url_kwarg = 'id'

# --- Gestión de Categorías (CRUD Genérico) ---

class CategoriaListView(ListView):
    model = Categoria
    template_name = 'gestion/categorias/lista.html'
    context_object_name = 'categorias'

class CategoriaCreateView(CreateView):
    model = Categoria
    form_class = CategoriaForm
    template_name = 'gestion/categorias/formulario.html'
    success_url = reverse_lazy('lista_categorias')

class CategoriaUpdateView(UpdateView):
    model = Categoria
    form_class = CategoriaForm
    template_name = 'gestion/categorias/formulario.html'
    success_url = reverse_lazy('lista_categorias')
    pk_url_kwarg = 'id'

class CategoriaDeleteView(DeleteView):
    model = Categoria
    template_name = 'gestion/categorias/eliminar.html'
    success_url = reverse_lazy('lista_categorias')
    pk_url_kwarg = 'id'

# --- Gestión de Etiquetas (CRUD Genérico) ---

class EtiquetaListView(ListView):
    model = Etiqueta
    template_name = 'gestion/etiquetas/lista.html'
    context_object_name = 'etiquetas'

class EtiquetaCreateView(CreateView):
    model = Etiqueta
    form_class = EtiquetaForm
    template_name = 'gestion/etiquetas/formulario.html'
    success_url = reverse_lazy('lista_etiquetas')

class EtiquetaUpdateView(UpdateView):
    model = Etiqueta
    form_class = EtiquetaForm
    template_name = 'gestion/etiquetas/formulario.html'
    success_url = reverse_lazy('lista_etiquetas')
    pk_url_kwarg = 'id'

class EtiquetaDeleteView(DeleteView):
    model = Etiqueta
    template_name = 'gestion/etiquetas/eliminar.html'
    success_url = reverse_lazy('lista_etiquetas')
    pk_url_kwarg = 'id'

def productos_caros(request):
    productos = Producto.objects.filter(precio__gt=500)
    return render(request, 'gestion/productos/productos_caros.html', {'productos': productos})