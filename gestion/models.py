from django.db import models

class Categoria(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True)

    def __str__(self):
        return self.nombre

class Etiqueta(models.Model):
    nombre = models.CharField(max_length=50)

    def __str__(self):
        return self.nombre

class DetalleProducto(models.Model):
    # Relación Uno a Uno inversa se definirá en Producto o aquí. 
    # Para seguir el patrón del compañero pero manteniendo tu estructura,
    # definiremos la relación en Producto para facilitar el Formulario.
    peso = models.DecimalField(max_digits=5, decimal_places=2, help_text="Peso en kg", null=True, blank=True)
    dimensiones = models.CharField(max_length=100, help_text="Ej: 20x30x10 cm", blank=True)

    def __str__(self):
        return f"Detalles: {self.dimensiones}, {self.peso}kg"

class Producto(models.Model):
    nombre = models.CharField(max_length=200)
    descripcion = models.TextField()
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField(default=0)
    
    # Relación Uno a Muchos
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE, related_name='productos')
    
    # Relación Muchos a Muchos
    etiquetas = models.ManyToManyField(Etiqueta, related_name='productos', blank=True)
    
    # Relación Uno a Uno (Mejora: Nullable para facilitar creación)
    detalle = models.OneToOneField(DetalleProducto, on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        return self.nombre