"""
These settings are here to use during tests, because django requires them.

In a real-world use case, apps in this project are installed into other
Django applications, so these settings will not be used.
"""



from os.path import abspath, dirname, join


def root(*args):
    """
    Get the absolute path of the given path relative to the project root.
    """
    return join(abspath(dirname(__file__)), *args)


DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': 'default.db',
        'USER': '',
        'PASSWORD': '',
        'HOST': '',
        'PORT': '',
    }
}

INSTALLED_APPS = (
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'example.apps.ExampleConfig',
    'example2.apps.Example2Config',
    'config_models',
    'tests',
    'release_util'
)

LOCALE_PATHS = [
    root('src', 'config_models', 'conf', 'locale'),
]

ROOT_URLCONF = 'config_models.urls'

SECRET_KEY = 'insecure-secret-key'
