from .base import *

DEBUG = False

ALLOWED_HOSTS = [
    "yourdomain.com",
    "www.yourdomain.com",
]

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": "dbname",
        "USER": "postgres",
        "PASSWORD": "...",
        "HOST": "...",
        "PORT": "5432",
    }
}