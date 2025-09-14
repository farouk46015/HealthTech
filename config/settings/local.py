"""
Local development settings for server project.
"""
from .base import *  # noqa

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = env(
    'DJANGO_SECRET_KEY',
    default='django-insecure-@)52f9qr#=_&n5s6xh@(v8x546_pt8gz#_c^5^%cgv%qibe8_='
)

ALLOWED_HOSTS = ["localhost", "0.0.0.0", "127.0.0.1"]

# Add debug_toolbar when in debug mode
INSTALLED_APPS += ["debug_toolbar"]

# Add debug_toolbar middleware
MIDDLEWARE.insert(1, "debug_toolbar.middleware.DebugToolbarMiddleware")
INTERNAL_IPS = ["127.0.0.1"]

# CORS settings for development
CORS_ALLOWED_ORIGINS = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
]

# Email backend for development
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
