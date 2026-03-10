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
    # A te appjaid:
    'workouts',
    # Formázás:
    'crispy_forms',
    'crispy_bootstrap5',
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
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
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
LANGUAGE_CODE = 'hu'  # Ha magyar nyelvet szeretnél: 'hu'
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
# Felhasználói autentikáció beállításai - JAVÍTOTT
LOGIN_URL = 'workouts:login'             # Ez javítja a "NoReverseMatch" hibát
LOGIN_REDIRECT_URL = 'workouts:homepage' # Ez pedig biztosítja, hogy belépés után jó helyre vigyen
LOGOUT_REDIRECT_URL = 'workouts:welcome_page' # Kilépés után a kezdőoldalra dob

CRISPY_ALLOWED_TEMPLATE_PACKS = "bootstrap5"
CRISPY_TEMPLATE_PACK = "bootstrap5"
