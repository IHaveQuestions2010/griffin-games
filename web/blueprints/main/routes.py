from flask import jsonify, render_template
from ...extensions import db
from ...models import User
from . import bp

@bp.route("/")
def index():
    return render_template("main/index.html")
