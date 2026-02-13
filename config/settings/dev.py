from .base import *

# В разработке DEBUG всегда включён
DEBUG = True

# Разрешаем все хосты локально
ALLOWED_HOSTS = ["*"]

# В dev не требуем SSL
DATABASES["default"]["CONN_MAX_AGE"] = 0

# Email в консоль (чтобы не отправлять реальные письма)
EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"

# Отключаем production security
SESSION_COOKIE_SECURE = False
CSRF_COOKIE_SECURE = False

# Более мягкие лимиты запросов
REST_FRAMEWORK["DEFAULT_THROTTLE_RATES"] = {
    "anon": "1000/day",
    "user": "10000/day",
}

# Разрешаем Swagger без ограничений
SPECTACULAR_SETTINGS["SERVE_PERMISSIONS"] = [
    "rest_framework.permissions.AllowAny"
]
