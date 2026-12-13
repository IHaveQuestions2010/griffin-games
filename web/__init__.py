import os
from flask import Flask

from .config import config_map
from .extensions import db

def create_app(config_name=None):
    app = Flask(__name__)

    config_name = config_name or os.environ.get("FLASK_ENV", "development")
    config_class = config_map[config_name]
    app.config.from_object(config_class)

    auth = app.config["AUTH"]
    auth.init_app(app)

    db.init_app(app)

    from .blueprints.main import bp as main_bp
    from .blueprints.admin import bp as admin_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(admin_bp)

    return app
