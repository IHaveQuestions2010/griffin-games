from flask import current_app, redirect, render_template, url_for

from ...auth import auth, get_user
from . import bp


@bp.route("/")
def index():
    user = get_user()
    print(user)

    if user and user["sub"] in current_app.config["ADMINS"]:
        return redirect(url_for('admin.index'))
    
    return render_template("main/index.html", user=user)

@bp.route("/login")
@auth.login_required(scopes=[])
def login(*, context):
    return redirect(url_for('main.index'))