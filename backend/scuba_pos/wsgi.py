# backend/scuba_pos/wsgi.py
import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "scuba_pos.settings")
application = get_wsgi_application()
