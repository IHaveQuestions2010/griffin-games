from . import create_app
from .extensions import db
from .models import User


def main():
    app = create_app()
    with app.app_context():
        db.create_all()
        existing_user = db.session.scalar(
            db.select(User).where(User.email == "demo@example.com")
        )
        if existing_user is None:
            db.session.add(User(full_name="Demo User", email="demo@example.com"))
            db.session.commit()


if __name__ == "__main__":
    main()
