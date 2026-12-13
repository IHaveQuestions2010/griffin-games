from flask import render_template
from . import bp
from ...decorators import login_required

@bp.route("/")
@login_required
def index(*, context):
    print("HELLO")
    print(context)
    return render_template("admin/index.html", context=context)