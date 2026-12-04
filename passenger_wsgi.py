import os
import site
import sys
from pathlib import Path

BASE_APP_DIR = Path(__file__).resolve().parent / 'CWC'
sys.path.insert(0, str(BASE_APP_DIR))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'CWC.settings')

_cpanel_venv = Path('/home3/cco113057/virtualenv/cwc/3.11/lib/python3.11/site-packages')
if _cpanel_venv.exists():
    site.addsitedir(str(_cpanel_venv))

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
