from django import forms
from .models import Producto, Categoria, Etiqueta, DetalleProducto

# Mixin para aplicar estilos Tailwind a todos los inputs
class TailwindMixin:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            current_classes = field.widget.attrs.get('class', '')
            # Clases base de Tailwind para inputs
            field.widget.attrs['class'] = f"{current_classes} border-2 border-black rounded-sm p-2 w-full text-lg focus:outline-none focus:border-gray-500 bg-white"

class CategoriaForm(TailwindMixin, forms.ModelForm):
    class Meta:
        model = Categoria
        fields = '__all__'

class EtiquetaForm(TailwindMixin, forms.ModelForm):
    class Meta:
        model = Etiqueta
        fields = '__all__'

class DetalleProductoForm(TailwindMixin, forms.ModelForm):
    class Meta:
        model = DetalleProducto
        fields = ['peso', 'dimensiones']

class ProductoForm(TailwindMixin, forms.ModelForm):
    # Campo personalizado para etiquetas (texto separado por comas)
    etiquetas_input = forms.CharField(
        required=False,
        label="Etiquetas",
        help_text="Introduce las etiquetas separadas por comas (ej: Oferta, Nuevo)",
        widget=forms.TextInput(attrs={'placeholder': 'Etiqueta 1, Etiqueta 2...'})
    )

    class Meta:
        model = Producto
        fields = ['nombre', 'descripcion', 'precio', 'stock', 'categoria']
        # Etiquetas se maneja manual, detalle en la vista
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Si estamos editando, pre-llenar el campo de texto con las etiquetas existentes
        if self.instance.pk:
            tags = self.instance.etiquetas.all()
            self.fields['etiquetas_input'].initial = ", ".join([t.nombre for t in tags])