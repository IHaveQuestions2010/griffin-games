from identity.flask import Auth
from get_docker_secret import get_docker_secret
import os

# Access environment variables and secrets directly because app.config is not available yet.
CLIENT_ID = os.getenv("CLIENT_ID")
AUTHORITY = os.getenv("AUTHORITY")
REDIRECT_URI = os.getenv("REDIRECT_URI")

if os.getenv("AM_I_A_DOCKER_CONTIANER", "No") == "Yes":
        CLIENT_SECRET = get_docker_secret("microsoft_client_secret")
else:
        CLIENT_SECRET = os.getenv("CLIENT_SECRET")

auth = Auth(app=None,
        authority=AUTHORITY,
        client_id=CLIENT_ID,
        client_credential=CLIENT_SECRET,
        redirect_uri=REDIRECT_URI
        )
