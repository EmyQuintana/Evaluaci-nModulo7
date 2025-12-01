# Sistema de Gestión de Productos - Django

Este proyecto es una aplicación web desarrollada con **Django** para la gestión integral de un inventario. Permite administrar productos, categorías y etiquetas de manera eficiente, con una interfaz moderna y limpia estilizada con **Tailwind CSS**.

---

## 📦 Funcionalidades

1. **Gestión de Productos**
   - Crear, editar, eliminar y listar productos.
   - **Búsqueda avanzada:** Filtrado de productos por nombre o por categoría.
   - **Filtro VIP:** Vista especial para visualizar productos de alto valor (precio > 500) mediante consultas optimizadas.
   - Asignación de detalles técnicos (peso y dimensiones) mediante relación Uno a Uno.
   
2. **Gestión de Categorías**
   - CRUD completo (Crear, Leer, Actualizar, Eliminar) para organizar los productos.

3. **Gestión de Etiquetas**
   - Sistema de etiquetado flexible (Relación Muchos a Muchos).
   - Gestión visual de etiquetas desde el listado.

4. **Interfaz de Usuario**
   - Diseño responsivo y moderno utilizando **Tailwind CSS**.
   - Menú de navegación intuitivo y mensajes de confirmación para acciones destructivas.

---

## 🖼 Capturas de pantalla

### Página principal
![Index](screenshot/inicio.jpg)

### Panel de administración Django
![Admin Django](screenshot/captura admin.jpg)

### Formulario de Registro/Login
![Login y Registro](screenshot/crear.jpg)

### Gestión de Productos (CRUD)
![CRUD Productos](screenshot/categoria.jpg)

### Gestión de Etiquetas
![CRUD Etiquetas](screenshot/etiquetas.jpg)

### Gestión de Categorías
![CRUD Categorías](screenshot/inventario.jpg)

---

## 🔧 Modelos de Datos

El sistema se basa en una arquitectura relacional sólida:

### Producto
El modelo principal del sistema.
- `nombre`: CharField
- `descripcion`: TextField
- `precio`: DecimalField
- `stock`: IntegerField
- **Relaciones:**
  - `categoria`: ForeignKey (Muchos a Uno)
  - `etiquetas`: ManyToManyField (Muchos a Muchos)
  - `detalle`: OneToOneField (Uno a Uno)

### Categoria
Clasificación principal de los productos.
- `nombre`: CharField
- `descripcion`: TextField (Opcional)

### Etiqueta
Marcadores para agrupar productos transversalmente (ej: "Oferta", "Nuevo").
- `nombre`: CharField

### DetalleProducto
Almacena especificaciones técnicas únicas para cada producto.
- `peso`: DecimalField (kg)
- `dimensiones`: CharField

---

## 🚀 Instalación y Configuración
⚙ Uso
Acceso Web: Abre tu navegador en http://127.0.0.1:8000/

Panel Administrativo: Accede a http://127.0.0.1:8000/admin/ para gestionar la base de datos directamente.

Navegación: Utiliza la barra superior para alternar entre Productos, Categorías y Etiquetas.

💻 Tecnologías Utilizadas
Python 3.12+

Django 5.2

Tailwind CSS (vía CDN para estilos rápidos y modernos)

PostgreSQL (Base de datos relacional)

HTML5 / CSS3


ESTRUCTURA 
.
│
├── manage.py
├── mi_empresa/             # Configuración principal del proyecto
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── gestion/                # Aplicación principal
│   ├── admin.py
│   ├── models.py
│   ├── forms.py            # Formularios con mixins de Tailwind
│   ├── views.py            # Vistas basadas en clases (CBV) y funciones
│   ├── urls.py
│   ├── static/             # Archivos estáticos (CSS, JS)
│   └── templates/          # Plantillas HTML
│       └── gestion/
│           ├── base.html
│           ├── index.html
│           ├── producto/
│           ├── categoria/
│           └── etiqueta/
│
└── assets/                 # Imágenes para este README