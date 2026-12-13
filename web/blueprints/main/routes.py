from flask import jsonify, render_template
from ...extensions import db
from ...models import User
from . import bp

@bp.route("/")
def index():
    return render_template("main/index.html")

@bp.get("/users")
def list_users():
    users = db.session.scalars(db.select(User).order_by(User.id)).all()
    return jsonify([
        {
            "id": user.id,
            "full_name": user.full_name,
            "email": user.email,
        }
        for user in users
    ])