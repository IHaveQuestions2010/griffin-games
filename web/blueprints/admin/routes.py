from flask import render_template, redirect, url_for, flash, current_app
from ...auth import auth, admin_required
from ...extensions import db
from ...models import User
from . import bp

@bp.route("/")
@admin_required
def index(*, context):
    return render_template("admin/index.html", user=context["user"])