"""
Minimal Django settings for P2_basic_01 (beginner To-Do API).

Only the essentials are kept so you can learn core Django first.
More advanced pieces from P2 (authentication, admin, sessions, CSRF,
CORS, Django REST Framework, and React) are intentionally left out
until you are ready to add them step by step.
"""

from pathlib import Path

# Points to the project root folder (P2_basic_01/)
BASE_DIR = Path(__file__).resolve().parent.parent

# Development-only secret key (use an environment variable in production)
SECRET_KEY = "dev-only-change-me-in-production"

# Helpful error pages while learning locally (set False in production)
DEBUG = True

ALLOWED_HOSTS = []

# Only our `todos` app is installed.
# No admin, auth, sessions, messages, corsheaders, or rest_framework yet.
INSTALLED_APPS = [
    "todos",
]

# Only Django's basic URL/request helper middleware is enabled.
# No authentication, session, CSRF, message, security, or CORS middleware yet.
MIDDLEWARE = [
    "django.middleware.common.CommonMiddleware",
]

# Where Django starts looking up URLs
ROOT_URLCONF = "todo_project.urls"

# Single-file SQLite database stored at P2_basic_01/db.sqlite3
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}

# Default primary key type for models (auto-incrementing 64-bit integer)
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# Store timestamps in UTC
TIME_ZONE = "UTC"
USE_TZ = True
