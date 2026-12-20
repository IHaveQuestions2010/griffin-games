import os
from pathlib import Path
from identity.flask import Auth
from get_docker_secret import get_docker_secret

basedir = Path(__file__).resolve().parent.parent


class Config:
    """Default config. The other configs build on it."""
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-only-do-not-use-in-prod")
    if os.getenv("AM_I_A_DOCKER_CONTIANER", "No") == "Yes":
        DB_HOSTNAME = os.getenv("DB_HOSTNAME")
        POSTGRES_PASSWORD = get_docker_secret('postgres_password')
    else:
        DB_HOSTNAME = "localhost"
        POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD")

    SQLALCHEMY_DATABASE_URI = f"postgresql+psycopg://{os.getenv('POSTGRES_USER')}:{get_docker_secret('postgres_password')}@{DB_HOSTNAME}:5432/{os.getenv('POSTGRES_DB')}"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    MAX_CONTENT_LENGTH = 5 * 1024 * 1024
    SESSION_TYPE = "filesystem"
    ADMINS = ["ihavequestions2010@gmail.com"]


class DevelopmentConfig(Config):
    DEBUG = True
    SQLALCHEMY_ECHO = True


class TestingConfig(Config):
    TESTING = True
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"
    WTF_CSRF_ENABLED = False


class ProductionConfig(Config):
    DEBUG = False
    SECRET_KEY = os.environ.get("SECRET_KEY")


config_map = {
    "development": DevelopmentConfig,
    "testing": TestingConfig,
    "production": ProductionConfig,
}