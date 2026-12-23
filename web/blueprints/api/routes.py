import csv
import os

from flask import jsonify, request

from ...auth import admin_required
from ...extensions import db
from ...models import User
from . import bp


@bp.route("/addUsers", methods=["POST"])
@admin_required
def addUsers(*, context):
    user_name = request.form.get("userName")
    user_email = request.form.get("userEmail")
    user_class = request.form.get("userClass")

    user_to_add = User(
        full_name=user_name, email=user_email, attending_class=user_class
    )

    db.session.add(user_to_add)
    db.session.commit()
    return jsonify(request.form)


@bp.route("/addUsersBulk", methods=["POST"])
@admin_required
def addUsersBulk(*, context):
    f = os.fdopen(request.files["file"].stream.fileno(), "rt", newline="")
    reader = csv.DictReader(f, delimiter=";")
    for row in reader:
        print(row)
        user_name = row["Name"]
        user_email = row["Email"]
        user_class = row["Class"]

        user_to_add = User(
            full_name=user_name, email=user_email, attending_class=user_class
        )

        db.session.add(user_to_add)
        db.session.commit()

    return jsonify(request.form)
