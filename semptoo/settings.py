"""Semptoo ayarları. Ortama göre değişen her şey ortam değişkeninden okunur."""

import os
from pathlib import Path

from django.core.exceptions import ImproperlyConfigured
from django.utils.csp import CSP

BASE_DIR = Path(__file__).resolve().parent.parent

# Varsayılan kapalıdır. Yerelde manage.py açar, Vercel'de kapalı kalır.
DEBUG = os.environ.get('DJANGO_DEBUG', '0') == '1'

SECRET_KEY = os.environ.get('DJANGO_SECRET_KEY', '')
if not SECRET_KEY:
    if not DEBUG:
        raise ImproperlyConfigured('DJANGO_SECRET_KEY ortam değişkeni tanımlı değil.')
    SECRET_KEY = 'yalnizca-yerel-gelistirme-icin'

# Virgülle ayrılır. DEBUG açıkken boşsa Django yalnızca localhost'u kabul eder.
ALLOWED_HOSTS = [
    host.strip()
    for host in os.environ.get('DJANGO_ALLOWED_HOSTS', '').split(',')
    if host.strip()
]

INSTALLED_APPS = [
    'django.contrib.staticfiles',
    'kart',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.middleware.csp.ContentSecurityPolicyMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'semptoo.urls'
WSGI_APPLICATION = 'semptoo.wsgi.application'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
            ],
        },
    },
]

# Sürüm 1 hiçbir şey saklamaz, bu yüzden veritabanı yok.
DATABASES = {}

LANGUAGE_CODE = 'tr'
TIME_ZONE = 'Europe/Istanbul'
USE_I18N = True
USE_TZ = True

STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'

# Canlıda her şey HTTPS üzerinden. Vercel HTTP isteklerini kendisi yönlendirir.
SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')
CSRF_COOKIE_SECURE = not DEBUG

# Tarayıcı yalnızca sitenin kendi dosyalarını yükler. Satır içi betik ve stil çalışmaz,
# sayfadan hiçbir yere istek ya da form gönderilemez.
SECURE_CSP = {
    'default-src': [CSP.NONE],
    'script-src': [CSP.SELF],
    'style-src': [CSP.SELF],
    'img-src': [CSP.SELF],
    'font-src': [CSP.SELF],
    'base-uri': [CSP.NONE],
    'form-action': [CSP.NONE],
    'frame-ancestors': [CSP.NONE],
}
