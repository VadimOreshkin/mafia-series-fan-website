import os
from pathlib import Path

from dotenv import load_dotenv


# Project directory / Корневая папка проекта
BASE_DIR = Path(__file__).resolve().parent.parent


# Load environment variables / Загружаем переменные окружения
load_dotenv(BASE_DIR / '.env')


# Security settings / Настройки безопасности
SECRET_KEY = os.environ['SECRET_KEY']

DEBUG = os.getenv('DEBUG', 'False') == 'True'

ALLOWED_HOSTS = []


# Installed applications / Установленные приложения
INSTALLED_APPS = [
    # Django
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    # Project applications / Приложения проекта
    'pages',
    'users',

    # Authentication / Авторизация
    'allauth',
    'allauth.account',
]


# Request processing / Обработка запросов
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'config.middleware.DefaultEnglishLocaleMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'allauth.account.middleware.AccountMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]


# URL configuration / Маршрутизация
ROOT_URLCONF = 'config.urls'


# Template configuration / Настройки шаблонов
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]


# WSGI application / Серверное приложение WSGI
WSGI_APPLICATION = 'config.wsgi.application'


# PostgreSQL database / База данных PostgreSQL
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': os.environ['DB_NAME'],
        'USER': os.environ['DB_USER'],
        'PASSWORD': os.environ['DB_PASSWORD'],
        'HOST': os.getenv('DB_HOST', 'localhost'),
        'PORT': os.getenv('DB_PORT', '5432'),
    }
}


# Password validation / Проверка паролей
AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


# Language settings / Настройки языка
LANGUAGE_CODE = 'en'

LANGUAGES = [
    ('en', 'English'),
    ('ru', 'Russian'),
]

LOCALE_PATHS = [
    BASE_DIR / 'locale',
]

# Remember the selected language for one year
# Запоминаем выбранный язык на один год
LANGUAGE_COOKIE_AGE = 60 * 60 * 24 * 365

USE_I18N = True


# Time settings / Настройки времени
TIME_ZONE = 'UTC'

USE_TZ = True


# Static files / Статические файлы
STATIC_URL = 'static/'


# Default primary key / Тип первичного ключа
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'


# Custom user model / Собственная модель пользователя
AUTH_USER_MODEL = 'users.User'


# Authentication backends / Способы авторизации
AUTHENTICATION_BACKENDS = [
    'django.contrib.auth.backends.ModelBackend',
    'allauth.account.auth_backends.AuthenticationBackend',
]


# Login and logout redirects
# Перенаправления после входа и выхода
LOGIN_URL = 'account_login'

LOGIN_REDIRECT_URL = 'home'

LOGOUT_REDIRECT_URL = 'home'


# Account registration and login
# Регистрация и вход в аккаунт
ACCOUNT_LOGIN_METHODS = {'email'}

ACCOUNT_SIGNUP_FIELDS = [
    'email*',
    'username*',
    'password1*',
    'password2*',
]

ACCOUNT_UNIQUE_EMAIL = True

ACCOUNT_EMAIL_VERIFICATION = 'mandatory'


# Development email settings
# Настройки отправки писем при разработке
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'

DEFAULT_FROM_EMAIL = 'noreply@example.com'
