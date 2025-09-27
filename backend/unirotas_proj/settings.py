from pathlib import Path
import os
from dotenv import load_dotenv

# === Paths ===
BASE_DIR = Path(__file__).resolve().parent.parent        # .../backend
FRONT_DIR = BASE_DIR.parent / "frontend"                 # <- corrige o typo aqui

# .env em backend/.env
load_dotenv(BASE_DIR / ".env")

# === Auth redirects ===
LOGIN_URL = "/accounts/login/"
LOGIN_REDIRECT_URL = "/accounts/after-login/"
LOGOUT_REDIRECT_URL = "/accounts/login/"

# === Security / Debug (via .env)
SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-unsafe")
DEBUG = os.getenv("DEBUG", "True").lower() in ("1", "true", "yes")

ALLOWED_HOSTS = ["www.unirotastransportes.com.br", "unirotastransportes.com.br", "localhost", "127.0.0.1"]
CSRF_TRUSTED_ORIGINS = [
    "https://unirotastransportes.com.br",
    "https://www.unirotastransportes.com.br",
]

# === Apps ===
INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    # apps do projeto
    "core",
    "accounts",
    "adminpanel",
    "clientpanel",
    "operations.apps.OperationsConfig",
]

# === Middleware (WhiteNoise logo após SecurityMiddleware) ===
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",  # <- MOVIDO pra cá
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "unirotas_proj.urls"

# === Templates ===
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        # aponta direto pro frontend/templates
        "DIRS": [FRONT_DIR / "templates"],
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

WSGI_APPLICATION = "unirotas_proj.wsgi.application"

# === Database ===
# Mantemos SQLite por enquanto; quando migrar pra Postgres, use as vars do .env.
if os.getenv("DB_ENGINE", "sqlite") == "postgres":
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.postgresql",
            "NAME": os.getenv("DB_NAME", "unirotas"),
            "USER": os.getenv("DB_USER", "unirotas"),
            "PASSWORD": os.getenv("DB_PASSWORD", ""),
            "HOST": os.getenv("DB_HOST", "127.0.0.1"),
            "PORT": os.getenv("DB_PORT", "5432"),
        }
    }
else:
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.sqlite3",
            "NAME": BASE_DIR / "db.sqlite3",
        }
    }

# === Password validators ===
AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

# === I18N / TZ ===
LANGUAGE_CODE = "pt-br"
TIME_ZONE = "America/Sao_Paulo"
USE_I18N = True
USE_TZ = True

# === Static files (WhiteNoise) ===
STATIC_URL = "/static/"
STATIC_ROOT = BASE_DIR / "staticfiles"                    # collectstatic sai aqui
STATICFILES_DIRS = [FRONT_DIR / "static"]                 # estáticos do frontend
STATICFILES_STORAGE = "whitenoise.storage.CompressedManifestStaticFilesStorage"

# === Media (uploads) ===
MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "media"

# === Default PK field ===
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
