from functools import wraps
from flask import current_app

def login_required(*args, **kwargs):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            auth = current_app.config["AUTH"]

            if not current_app.config["DEBUG"]:
                return auth.login_required()(func)(*args, **kwargs)

            context = {
                "user": {
                    "name": "Local Developer",
                    "preferred_username": "developer@localhost"
                },
                "access_token": None
            }
    
            return func(*args, context=context, **kwargs)
    
        return wrapper
    
    if len(args) == 1 and callable(args[0]) and not kwargs:
        return decorator(args[0])
    
    return decorator