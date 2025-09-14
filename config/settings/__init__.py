"""
Settings loader for server project.
"""
import os

# Load the appropriate settings based on the DJANGO_SETTINGS_MODULE environment variable
# If not set, default to local settings for development
environment = os.environ.get('DJANGO_SETTINGS_MODULE', 'config.settings.local')

if environment == 'config.settings.production':
    from .production import *  # noqa
else:
    from .local import *  # noqa
