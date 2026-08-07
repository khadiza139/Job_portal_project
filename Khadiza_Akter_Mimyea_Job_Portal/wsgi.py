"""
WSGI config for Khadiza_Akter_Mimyea_Job_Portal.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/stable/howto/deployment/wsgi/
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Khadiza_Akter_Mimyea_Job_Portal.settings')

application = get_wsgi_application()
