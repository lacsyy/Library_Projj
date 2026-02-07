"""
WSGI config for library_CRUD_Project project.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'library_CRUD_Project.settings')

application = get_wsgi_application()
