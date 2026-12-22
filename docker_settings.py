"""Настройки для локальной демонстрации в Docker."""
import os
from pathlib import Path
from django.core.management.utils import get_random_secret_key

DATA_DIR = Path(__file__).resolve().parent / "data"
DATA_DIR.mkdir(exist_ok=True)
key_file = DATA_DIR / "django_secret"
if not key_file.exists():
    key_file.write_text(get_random_secret_key(), encoding="utf-8")
os.environ["DJANGO_SECRET_KEY"] = key_file.read_text(encoding="utf-8").strip()

from L4.settings import *  # noqa: E402,F403

SECRET_KEY = os.environ["DJANGO_SECRET_KEY"]
DATABASES["default"]["NAME"] = DATA_DIR / "db.sqlite3"
ALLOWED_HOSTS = ["127.0.0.1", "localhost"]
DEBUG = True  # Только для локального runserver со статическими файлами.
