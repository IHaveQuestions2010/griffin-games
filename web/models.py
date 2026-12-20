from sqlalchemy.orm import Mapped, mapped_column

from .extensions import db


class User(db.Model):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    full_name: Mapped[str | None] = mapped_column(db.Text)
    email: Mapped[str | None] = mapped_column(db.Text)
    attending_class: Mapped[str] = mapped_column(db.Text)
    out_of_the_game: Mapped[bool] = mapped_column(db.Boolean, default=False)
