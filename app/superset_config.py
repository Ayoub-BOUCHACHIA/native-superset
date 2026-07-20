# superset_config.py
import os

SQLALCHEMY_DATABASE_URI = os.environ.get("SQLALCHEMY_DATABASE_URI")

# Idem pour Redis / Celery si tu les utilises
REDIS_HOST = os.environ.get("REDIS_HOST", "redis")
REDIS_PORT = os.environ.get("REDIS_PORT", 6379)

# Langue par défaut de l'interface
BABEL_DEFAULT_LOCALE = "fr"

# Langues disponibles dans le sélecteur de langue (icône drapeau en haut à droite)
LANGUAGES = {
    "en": {"flag": "us", "name": "English"},
    "fr": {"flag": "fr", "name": "French"},
}