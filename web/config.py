import os
from pathlib import Path
from identity.flask import Auth
from get_docker_secret import get_docker_secret

basedir = Path(__file__).resolve().parent.parent


class Config:
    """Default config. The other configs build on it."""
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-only-do-not-use-in-prod")
    SQLALCHEMY_DATABASE_URI = f"postgresql+psycopg://{os.getenv('POSTGRES_USER')}:{get_docker_secret('postgres_password')}@db:5432/{os.getenv('POSTGRES_DB')}"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    MAX_CONTENT_LENGTH = 5 * 1024 * 1024
    SESSION_TYPE = "filesystem"
    AUTH = Auth(app=None,
        authority=os.getenv("AUTHORITY"),
        client_id=os.getenv("CLIENT_ID"),
        client_credential=os.getenv("CLIENT_SECRET"),
        redirect_uri=os.getenv("REDIRECT_URI"),
        oidc_authority=os.getenv("OIDC_AUTHORITY"),
        b2c_tenant_name=os.getenv('B2C_TENANT_NAME'),
        b2c_signup_signin_user_flow=os.getenv('SIGNUPSIGNIN_USER_FLOW'),
        b2c_edit_profile_user_flow=os.getenv('EDITPROFILE_USER_FLOW'),
        b2c_reset_password_user_flow=os.getenv('RESETPASSWORD_USER_FLOW')
    )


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