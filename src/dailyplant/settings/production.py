import os
from pathlib import Path

import sentry_sdk
from sentry_sdk.integrations.django import DjangoIntegration

from .base import *

DEBUG = False

# ManifestStaticFilesStorage is recommended in production, to prevent
# outdated JavaScript / CSS assets being served from cache
# (e.g. after a Wagtail upgrade).
# See https://docs.djangoproject.com/en/6.0/ref/contrib/staticfiles/#manifeststaticfilesstorage
STORAGES["staticfiles"]["BACKEND"] = "dailyplant.storage.ManifestStaticFilesStorage"

ALLOWED_HOSTS = os.environ["DJANGO_ALLOWED_HOSTS"].split(",")
SECRET_KEY = Path(os.environ["DJANGO_SECRET_KEY_FILE"]).read_text().strip()

WAGTAILADMIN_BASE_URL = os.environ["WAGTAILADMIN_BASE_URL"]

# Deployment settings
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
SESSION_COOKIE_SECURE = True
SECURE_SSL_REDIRECT = True
# Handled by proxy for all responses
SECURE_CONTENT_TYPE_NOSNIFF = False
CSRF_COOKIE_SECURE = True

INSTALLED_APPS += [
    "django.contrib.postgres",
]

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": os.environ["POSTGRES_DB"],
        "USER": os.environ["POSTGRES_USER"],
        "HOST": os.environ["POSTGRES_HOST"],
        "PASSWORD": Path(os.environ["POSTGRES_PASSWORD_FILE"]).read_text().strip(),
        "PORT": 5432,
    }
}

DEFAULT_FROM_EMAIL = os.environ.get("DJANGO_DEFAULT_FROM_EMAIL")
MAILERS = {
    "default": {
        "BACKEND": "django.core.mail.backends.smtp.EmailBackend",
        "OPTIONS": {
            "host": os.environ.get("DJANGO_EMAIL_HOST"),
            "username": os.environ.get("DJANGO_EMAIL_HOST_USER"),
            "password": os.environ.get("DJANGO_EMAIL_HOST_PASSWORD"),
            "port": 587,
            "use_tls": True,
        },
    },
}

CACHES = {
    "default": {
        "BACKEND": "django.core.cache.backends.memcached.PyMemcacheCache",
        "LOCATION": os.environ["MEMCACHED_LOCATIONS"].split(","),
    },
}

if os.environ.get("SENTRY_DSN_FILE"):
    sentry_sdk.init(
        dsn=Path(os.environ["SENTRY_DSN_FILE"]).read_text().strip(),
        send_default_pii=False,
        integrations=[DjangoIntegration()],
    )

if os.environ.get("WAGTAIL_SITE_NAME"):
    WAGTAIL_SITE_NAME = os.environ["WAGTAIL_SITE_NAME"]

try:
    from .local import *
except ImportError:
    pass
