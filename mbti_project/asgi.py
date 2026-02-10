"""
ASGI config for mbti_project project.
"""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mbti_project.settings')

application = get_asgi_application()
