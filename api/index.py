import os
import shutil
from pathlib import Path

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ConnectHub.settings')

if os.environ.get('VERCEL') and not Path('/tmp/db.sqlite3').exists():
    source = Path(__file__).resolve().parent.parent / 'db.sqlite3'
    if source.exists():
        shutil.copy2(source, '/tmp/db.sqlite3')

from django.core.wsgi import get_wsgi_application

django_app = get_wsgi_application()


def app(environ, start_response):
    path = environ.get('PATH_INFO', '')
    if path.startswith('/api/index.py'):
        environ['PATH_INFO'] = path[len('/api/index.py'):] or '/'
    environ['SCRIPT_NAME'] = ''
    return django_app(environ, start_response)
