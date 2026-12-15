from flask import render_template
from ...auth import auth
from . import bp

@bp.route("/")
@auth.login_required
def index(*, context):
    return render_template("admin/index.html", user=context["user"])