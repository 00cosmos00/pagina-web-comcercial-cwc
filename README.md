# Comercial CWC Ltda. (`comercialcwc.cl`)

Sitio web corporativo, catálogo con fichas individuales SEO y panel administrable en **Django 5.2** para **Comercial CWC Ltda.** (Camino Alerce, Puerto Montt).

## Ejecución en entorno local

```powershell
.\.venv\Scripts\python.exe CWC\manage.py migrate
.\.venv\Scripts\python.exe CWC\manage.py seed_preview
.\.venv\Scripts\python.exe CWC\manage.py runserver 127.0.0.1:8000
```

## Guía de puesta en marcha en cPanel (`comercialcwc.cl`)

### Paso 1: Actualizar las descripciones en phpMyAdmin (sin perder datos)
1. Abre **phpMyAdmin** en cPanel y selecciona la base de datos **`cco113057_cwc`**.
2. Ve a la pestaña **Importar**.
3. Sube el archivo `sql/actualizar_descripciones_cwc.sql` y haz clic en **Importar / Continuar**.
   - Esto convierte las tablas a `utf8mb4` y carga las 59 descripciones SEO de tus productos reales sin borrar ningún registro.

### Paso 2: Clonar o actualizar el repositorio Git en cPanel
1. En cPanel, haz un respaldo o renombra la carpeta antigua `/home3/cco113057/cwc` (por ejemplo a `cwc_respaldo`).
2. Abre **Git™ Version Control** en cPanel → **Create**:
   - **Clone URL:** `https://github.com/00cosmos00/pagina-web-comcercial-cwc.git`
   - **Repository Path:** `/home3/cco113057/cwc`
   - **Repository Name:** `pagina-web-comcercial-cwc`
3. Entra a **Manage** del repositorio creado → pestaña **Pull or Deploy** → haz clic en **Deploy HEAD Commit** (el archivo `.cpanel.yml` copiará automáticamente `css`, `js` e `img` hacia `/home3/cco113057/public_html/static/` y reiniciará Passenger).

### Paso 3: Crear el archivo `.env` en `/home3/cco113057/cwc/.env`
Desde el **Administrador de Archivos** de cPanel, crea `/home3/cco113057/cwc/.env` con:

```ini
DJANGO_SECRET_KEY=pon-aqui-una-clave-larga-segura
DJANGO_DEBUG=False
DJANGO_ALLOWED_HOSTS=comercialcwc.cl,www.comercialcwc.cl
DB_ENGINE=mysql
DB_NAME=cco113057_cwc
DB_USER=cco113057
DB_PASSWORD=TU_CLAVE_MYSQL_DEL_HOSTING
DB_HOST=localhost
DB_PORT=3306
```

### Paso 4: Reiniciar la aplicación Python
En cPanel → **Setup Python App** → clic en **Restart** sobre la aplicación `/home3/cco113057/cwc` (o actualiza la fecha de `/home3/cco113057/cwc/tmp/restart.txt`).
