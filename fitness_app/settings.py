import os
from pathlib import Path

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = 'django-insecure-$b^%eyv(*-_x_hzlz^b9*8=8jvxebvz#=ma&vt)^4jj$v&=e(r'

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True

ALLOWED_HOSTS = []

# Application definition
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    # Add your app here
    'workouts',  # Regisztrálja a workouts alkalmazást
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'fitness_app.urls'

# Templatedirektívák hozzáadása
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],  # Hozzáadjuk a 'templates' mappát
        'APP_DIRS': True,  # Engedélyezi az alkalmazások mappáin belüli sablonok keresését
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'fitness_app.wsgi.application'

# Database
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'fitness_app',
        'USER': 'root',
        'PASSWORD': '04Achilleus!',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}

# Password validation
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

# Internationalization
LANGUAGE_CODE = 'en-us'  # Ha magyar nyelvet szeretnél: 'hu'
TIME_ZONE = 'UTC'  # Ha magyar időzónát szeretnél: 'Europe/Budapest'
USE_I18N = True
USE_TZ = True

# Static files (CSS, JavaScript, Images)
STATIC_URL = 'static/'

# Ha statikus fájlokat használsz, ide írhatod a könyvtárakat:
STATICFILES_DIRS = [BASE_DIR / 'static']

# Média fájlok kezelése
MEDIA_URL = '/media/'  # URL, ahonnan a felhasználók hozzáférhetnek
MEDIA_ROOT = BASE_DIR / 'media'  # A fájlok helyi tárolási helye

# Default primary key field type
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# Felhasználói autentikáció beállításai
LOGIN_REDIRECT_URL = '/workouts/'  # Irányítás az edzések listájához bejelentkezés után
LOGOUT_REDIRECT_URL = '/'  # Irányítás a kezdőlapra kijelentkezés után
LOGIN_URL = 'login'  # A bejelentkezési oldal URL-je

