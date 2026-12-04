#!/bin/bash
# Despliegue / actualización de Comercial CWC en cPanel
# Uso:  bash ~/cwc/deploy.sh
set -e

APP_DIR="/home3/cco113057/cwc"
VENV="/home3/cco113057/virtualenv/cwc/3.11/bin/activate"
PUBLIC_STATIC="/home3/cco113057/public_html/static"

cd "$APP_DIR"
echo ">> Descargando última versión desde GitHub..."
git pull origin main

echo ">> Activando entorno virtual e instalando dependencias..."
source "$VENV"
pip install -r requirements.txt --quiet

echo ">> Sincronizando migraciones sin modificar tablas existentes..."
python CWC/manage.py migrate producto --fake --noinput
python CWC/manage.py migrate --noinput

echo ">> Copiando estilos, scripts e imágenes a public_html/static..."
mkdir -p "$PUBLIC_STATIC/css" "$PUBLIC_STATIC/js" "$PUBLIC_STATIC/img"
cp -Rf CWC/static/css/* "$PUBLIC_STATIC/css/"
cp -Rf CWC/static/js/*  "$PUBLIC_STATIC/js/"
cp -Rf CWC/static/img/* "$PUBLIC_STATIC/img/"

echo ">> Reiniciando aplicación..."
mkdir -p tmp
touch tmp/restart.txt

echo ">> ¡Listo! Revisa https://comercialcwc.cl"
