"""
Configuration settings for the CMD Master application.
"""
import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))


class Config:
    """Base configuration shared across environments."""

    # Secret key used for session signing and CSRF protection.
    SECRET_KEY = os.environ.get("SECRET_KEY", "cmd-master-dev-secret-key-change-in-production")

    # SQLite database stored inside the instance folder.
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "DATABASE_URL", "sqlite:///" + os.path.join(BASE_DIR, "instance", "database.db")
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Session / cookie hardening.
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    REMEMBER_COOKIE_DURATION = 60 * 60 * 24 * 30  # 30 days

    # CSRF protection (Flask-WTF).
    WTF_CSRF_ENABLED = True
    WTF_CSRF_TIME_LIMIT = None

    # Application specific settings.
    MIN_PASSWORD_LENGTH = 8
    XP_PER_CORRECT_COMMAND = 10
    XP_ACCURACY_BONUS_THRESHOLD = 95
    XP_ACCURACY_BONUS = 5
    XP_PER_LEVEL_BASE = 100
    XP_PER_LEVEL_GROWTH = 1.12
    MAX_LEVEL = 100


class DevelopmentConfig(Config):
    DEBUG = True


class ProductionConfig(Config):
    DEBUG = False


config_by_name = {
    "development": DevelopmentConfig,
    "production": ProductionConfig,
}
