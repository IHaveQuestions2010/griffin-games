from flask import render_template

from ...auth import admin_required
from ...extensions import db
from ...models import User
from . import bp


@bp.route("/")
@admin_required
def index(*, context):
    return render_template("admin/index.html", user=context["user"])

@bp.route("/users")
@admin_required
def userOverview(*, context):
    users = db.session.execute(db.select(User).order_by(User.id)).scalars()

    return render_template("admin/users.html", users=users)