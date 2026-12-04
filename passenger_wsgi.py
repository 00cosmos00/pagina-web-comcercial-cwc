import sys, os

# Ruta al proyecto
sys.path.insert(0, '/home3/cco113057/cwc/CWC')
os.environ['DJANGO_SETTINGS_MODULE'] = 'CWC.settings'

# Ruta al entorno virtual (ajústala si tu entorno tiene otro nombre)
import site
site.addsitedir('/home3/cco113057/virtualenv/cwc/3.11/lib/python3.11/site-packages')

# Cargar la aplicación WSGI de Django
from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()