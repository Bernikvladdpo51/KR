import os
SECRET_KEY = os.environ['APP_KEY']
ALLOWED_HOSTS = ['localhost','127.0.0.1','registry','testserver']
ROOT_URLCONF = 'urls'
INSTALLED_APPS = ['rooms']
MIDDLEWARE = ['django.middleware.csrf.CsrfViewMiddleware']
TEMPLATES = [dict(BACKEND='django.template.backends.django.DjangoTemplates',
                  DIRS=['/app/templates'], APP_DIRS=True)]
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
if os.getenv('ROLE') == 'registry':
    DATABASES = {'default': dict(
        ENGINE='django.db.backends.postgresql',
        NAME='rooms', USER='rooms', HOST='db',
        PASSWORD=os.environ['PG_KEY'], OPTIONS={'connect_timeout':3})}
