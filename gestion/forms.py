from django import forms
from .models import Producto, Categoria, Etiqueta, DetalleProducto

# Mixin para aplicar estilos Tailwind a todos los inputs
class TailwindMixin:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            current_classes = field.widget.attrs.get('class', '')
            # Si es un checkbox, usamos clases diferentes para que no se vea extraño
            if isinstance(field.widget, forms.CheckboxSelectMultiple):
                field.widget.attrs['class'] = f"{current_classes} p-2 bg-white"
            else:
                # Clases base de Tailwind para inputs normales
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
        widgets = {
             'peso': forms.NumberInput(attrs={'step': '0.01'}),
        }

class ProductoForm(TailwindMixin, forms.ModelForm):
    # Requerimiento cumplido: Etiquetas como Checkbox Multiple
    etiquetas = forms.ModelMultipleChoiceField(
        queryset=Etiqueta.objects.all(),
        widget=forms.CheckboxSelectMultiple,
        required=False,
        label="Etiquetas",
        help_text="Selecciona una o varias etiquetas"
    )

    class Meta:
        model = Producto
        fields = ['nombre', 'descripcion', 'precio', 'stock', 'categoria', 'etiquetas']