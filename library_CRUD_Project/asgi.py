"""
ASGI config for library_CRUD_Project project.
"""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'library_CRUD_Project.settings')

application = get_asgi_application()
