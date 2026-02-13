import os
from pathlib import Path
from decouple import config
import dj_database_url

# -------------------------------------------------------------------
#для отправки сообщений в Telegram
# -------------------------------------------------------------------
TELEGRAM_BOT_TOKEN = config("TELEGRAM_BOT_TOKEN", default="")
TELEGRAM_CHAT_ID = config("TELEGRAM_CHAT_ID", default="")

# Базовая директория проекта (корень)
BASE_DIR = Path(__file__).resolve().parent.parent.parent

# Секретный ключ (обязательно хранить в .env)
SECRET_KEY = config("SECRET_KEY")

# Режим отладки (True только для разработки)
DEBUG = config("DEBUG", default=False, cast=bool)

# Разрешённые домены
ALLOWED_HOSTS = config(
    "ALLOWED_HOSTS",
    default="127.0.0.1,localhost",
    cast=lambda v: [s.strip() for s in v.split(",")]
)

# -------------------------------------------------------------------
# Приложения
# -------------------------------------------------------------------

# Встроенные Django-приложения
DJANGO_APPS = [
    "django.contrib.admin",          # Админ-панель
    "django.contrib.auth",           # Аутентификация
    "django.contrib.contenttypes",   # Работа с типами моделей
    "django.contrib.sessions",       # Сессии
    "django.contrib.messages",       # Сообщения
    "django.contrib.staticfiles",    # Статические файлы
]

# Сторонние библиотеки
THIRD_PARTY_APPS = [
    "rest_framework",                # DRF для API
    "drf_spectacular",               # Swagger / OpenAPI
    "corsheaders",                   # CORS для фронтенда
    "django_filters",                # Фильтрация запросов
]

# Локальные приложения проекта
LOCAL_APPS = [
    "apps.users",                    # Пользователи
    "apps.clinic",                   # Информация о клинике
    "apps.services",                 # Услуги
    "apps.appointments",             # Записи пациентов
    "apps.reviews",                  # Отзывы
    "apps.cases",                    # Кейсы до/после
    "apps.notifications",            # Уведомления
    "apps.content",                   # Статические страницы (о нас, контакты и т.д.)
]

# Объединяем все приложения
INSTALLED_APPS = DJANGO_APPS + THIRD_PARTY_APPS + LOCAL_APPS

# -------------------------------------------------------------------
# Middleware (промежуточные обработчики)
# -------------------------------------------------------------------

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",  # Базовая безопасность
    "django.middleware.security.SecurityMiddleware", # Защита от атак (HSTS, XSS и т.д.)
    "whitenoise.middleware.WhiteNoiseMiddleware",# Быстрая отдача статических файлов в продакшене
    "corsheaders.middleware.CorsMiddleware",          # Разрешение CORS
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",      # Защита от CSRF
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",  # Защита от iframe-атак
]

# Главный файл маршрутов
ROOT_URLCONF = "config.urls"

# WSGI-приложение для production (Gunicorn)
WSGI_APPLICATION = "config.wsgi.application"

# -------------------------------------------------------------------
# Шаблоны (если используются HTML-страницы)
# -------------------------------------------------------------------

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],  # Общая папка шаблонов
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

# -------------------------------------------------------------------
# База данных (только PostgreSQL)
# -------------------------------------------------------------------

DATABASE_URL = config("DATABASE_URL", default=None)

if DATABASE_URL:
    DATABASES = {
        "default": dj_database_url.parse(
            DATABASE_URL,
            conn_max_age=600,
            ssl_require= False  # В зависимости от окружения, может потребоваться True
        )
    }
else:
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.sqlite3",
            "NAME": BASE_DIR / "db.sqlite3",
        }
    }



# -------------------------------------------------------------------
# Кастомная модель пользователя
# -------------------------------------------------------------------

# AUTH_USER_MODEL = "users.User"

# -------------------------------------------------------------------
# Валидаторы пароля
# -------------------------------------------------------------------

AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

# -------------------------------------------------------------------
# Локализация
# -------------------------------------------------------------------

LANGUAGE_CODE = "ru"
TIME_ZONE = "Asia/Bishkek"
USE_I18N = True
USE_TZ = True

# -------------------------------------------------------------------
# Статика и медиа
# -------------------------------------------------------------------

STATIC_URL = "/static/"                  # URL для статики
STATIC_ROOT = BASE_DIR / "staticfiles"  # Куда собирается collectstatic
STATICFILES_STORAGE = "whitenoise.storage.CompressedManifestStaticFilesStorage" # Эффективная отдача статики в продакшене

MEDIA_URL = "/media/"                   # URL для медиа
MEDIA_ROOT = BASE_DIR / "media"         # Где хранятся файлы

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# -------------------------------------------------------------------
# DRF (настройки API)
# -------------------------------------------------------------------

REST_FRAMEWORK = {
    # JWT-аутентификация
    "DEFAULT_AUTHENTICATION_CLASSES": (
        "rest_framework_simplejwt.authentication.JWTAuthentication",
    ),

    # Разрешения по умолчанию
    "DEFAULT_PERMISSION_CLASSES": (
        "rest_framework.permissions.AllowAny",
    ),

    # Swagger схема
    "DEFAULT_SCHEMA_CLASS": "drf_spectacular.openapi.AutoSchema",

    # Фильтрация
    "DEFAULT_FILTER_BACKENDS": [
        "django_filters.rest_framework.DjangoFilterBackend"
    ],

    # Ограничение количества запросов (защита от спама)
    "DEFAULT_THROTTLE_CLASSES": [
        "rest_framework.throttling.AnonRateThrottle",
        "rest_framework.throttling.UserRateThrottle",
    ],
    "DEFAULT_THROTTLE_RATES": {
        "anon": "100/day",   # 100 запросов в день для анонимных
        "user": "1000/day",  # 1000 для авторизованных
    },
}

# -------------------------------------------------------------------
# Swagger (OpenAPI)
# -------------------------------------------------------------------

SPECTACULAR_SETTINGS = {
    "TITLE": "Dr. Eliyar Dental Clinic API",
    "DESCRIPTION": "Backend API for dental clinic appointment system",
    "VERSION": "1.0.0",
    "SERVE_INCLUDE_SCHEMA": False,
}

# -------------------------------------------------------------------
# CORS (разрешённые фронтенд-домены)
# -------------------------------------------------------------------

CORS_ALLOWED_ORIGINS = config(
    "CORS_ALLOWED_ORIGINS",
    default="http://localhost:3000",
    cast=lambda v: [s.strip() for s in v.split(",")]
)

CORS_ALLOW_CREDENTIALS = True

# -------------------------------------------------------------------
# =========================
# EMAIL SETTINGS
# =========================

EMAIL_BACKEND = "django.core.mail.backends.smtp.EmailBackend"

EMAIL_HOST = config("EMAIL_HOST", default="smtp.gmail.com")
EMAIL_PORT = config("EMAIL_PORT", default=587, cast=int)
EMAIL_USE_TLS = config("EMAIL_USE_TLS", default=True, cast=bool)

EMAIL_HOST_USER = config("EMAIL_HOST_USER", default="")
EMAIL_HOST_PASSWORD = config("EMAIL_HOST_PASSWORD", default="")

DEFAULT_FROM_EMAIL = config(
    "DEFAULT_FROM_EMAIL",
    default="noreply@clinic.com"
)

# -------------------------------------------------------------------
# Redis и Celery (очереди задач)
# -------------------------------------------------------------------
REDIS_URL = config("REDIS_URL", default="redis://127.0.0.1:6379/0")

CELERY_BROKER_URL = REDIS_URL
CELERY_RESULT_BACKEND = REDIS_URL
CELERY_ACCEPT_CONTENT = ["json"]
CELERY_TASK_SERIALIZER = "json"

# -------------------------------------------------------------------
# Production-безопасность
# -------------------------------------------------------------------

if not DEBUG:
    SESSION_COOKIE_SECURE = True              # Куки только по HTTPS
    CSRF_COOKIE_SECURE = True
    SECURE_BROWSER_XSS_FILTER = True          # Защита от XSS
    SECURE_CONTENT_TYPE_NOSNIFF = True        # Запрет MIME sniffing
    SECURE_HSTS_SECONDS = 31536000            # HSTS на 1 год
    SECURE_HSTS_INCLUDE_SUBDOMAINS = True
    SECURE_HSTS_PRELOAD = True
