import os
from flask import Flask

from .config import config_map
from .extensions import db
from .auth import auth
from . import models

def create_app(config_name=None):
    app = Flask(__name__)

    config_name = config_name or os.environ.get("FLASK_ENV", "development")
    config_class = config_map[config_name]
    app.config.from_object(config_class)

    auth.init_app(app)

    db.init_app(app)
    with app.app_context():
        db.create_all()

    from .blueprints.main import bp as main_bp
    from .blueprints.admin import bp as admin_bp
    from .blueprints.api import bp as api_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(api_bp)

    return app
