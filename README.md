# Comercial CWC Ltda. (`comercialcwc.cl`)

Sitio web corporativo y catálogo administrable desarrollado en **Django 5.2** para **Comercial CWC Ltda.** (Puerto Montt, Chile).

## Características de esta renovación

- **100 % compatible con la base de datos SQL existente (`cco113057_cwc`)**: se mantienen intactas las tablas `producto_categoria` y `producto_producto` sin migraciones destructivas, conservando todos los productos y categorías ya subidos en producción.
- **Identidad visual renovada y unificada**: sistema de diseño moderno (`static/css/cwc.css`) inspirado en maderas nobles del sur de Chile, eliminando plantillas antiguas desconectadas.
- **Catálogo interactivo**: filtrado por categoría con contadores, buscador instantáneo en vivo, visor ampliado (*lightbox* nativo `<dialog>`) y botón de cotización directa por WhatsApp en cada producto.
- **Panel administrativo mejorado y protegido**: vistas protegidas con `@login_required`, creación/edición/eliminación segura por `POST` + CSRF tanto de productos como de categorías.
- **Seguridad de credenciales**: configuración mediante archivo `.env` (excluido de Git) compatible tanto con SQLite local como con MySQL en cPanel/Passenger.

## Ejecución en entorno local

```powershell
# 1. Activar o usar el entorno virtual
.\.venv\Scripts\python.exe CWC\manage.py migrate

# 2. Iniciar servidor local
.\.venv\Scripts\python.exe CWC\manage.py runserver 127.0.0.1:8000
```

## Despliegue en cPanel (conservando datos MySQL)

1. Copia `.env.example` a `.env` en el servidor y configura `DB_ENGINE=mysql` junto con `DB_NAME`, `DB_USER` y `DB_PASSWORD` de tu hosting.
2. Sube la carpeta `CWC/` y ejecuta `collectstatic` hacia `public_html/static` (la carpeta `public_html/media/productos` existente se conserva tal cual).
3. Reinicia la aplicación Python en cPanel (`touch tmp/restart.txt`).
