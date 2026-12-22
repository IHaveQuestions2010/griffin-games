import os
from functools import wraps

from flask import current_app, session
from get_docker_secret import get_docker_secret
from identity.flask import Auth
from identity.web import Auth as WebAuth

# Access environment variables and secrets directly because app.config is not available yet.
CLIENT_ID = os.getenv("CLIENT_ID")
AUTHORITY = os.getenv("AUTHORITY")
REDIRECT_URI = os.getenv("REDIRECT_URI")

if os.getenv("AM_I_A_DOCKER_CONTIANER", "No") == "Yes":
    CLIENT_SECRET = get_docker_secret("microsoft_client_secret")
else:
    CLIENT_SECRET = os.getenv("CLIENT_SECRET")

auth = Auth(
    app=None,
    authority=AUTHORITY,
    client_id=CLIENT_ID,
    client_credential=CLIENT_SECRET,
    redirect_uri=REDIRECT_URI,
)

web_auth = WebAuth(
    session=session,
    authority=AUTHORITY,
    client_id=CLIENT_ID,
    client_credential=CLIENT_SECRET,
)


def admin_required(func):
    @auth.login_required
    @wraps(func)
    def wrapper(*args, **kwargs):
        context = kwargs.get("context", {})
        if context["user"]["sub"] not in current_app.config["ADMINS"]:
            raise PermissionError("Admin access required")
        return func(*args, **kwargs)

    return wrapper

def get_user():
    return web_auth.get_user()