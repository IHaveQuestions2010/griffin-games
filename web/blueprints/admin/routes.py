from flask import render_template

from ...auth import admin_required
from . import bp


@bp.route("/")
@admin_required
def index(*, context):
    return render_template("admin/index.html", user=context["user"])
