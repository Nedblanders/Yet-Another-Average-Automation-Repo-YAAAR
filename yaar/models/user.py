from flask_login import UserMixin
from sqlalchemy import func
from werkzeug.security import check_password_hash, generate_password_hash

from yaar.extensions import db


class User(UserMixin, db.Model):
    __tablename__ = "users"
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    first_name = db.Column(db.String(64), nullable=True)
    last_name = db.Column(db.String(64), nullable=True)
    team = db.Column(db.String(64), nullable=True)
    profile_image = db.Column(
        db.String(255), nullable=True, default="IMG/profiles/CapnCoder.png"
    )
    password_hash = db.Column(db.String(128), nullable=False)
    is_admin = db.Column(db.Boolean, default=False)
    scripts = db.relationship("Script", back_populates="creator", foreign_keys="Script.creator_id")
    notifications = db.relationship(
        "UserNotification",
        back_populates="user",
        cascade="all, delete-orphan",
    )

    def set_password(self, password: str) -> None:
        self.password_hash = generate_password_hash(password)

    def check_password(self, password: str) -> bool:
        return check_password_hash(self.password_hash, password)

    def __repr__(self):
        return f"Id={self.id}, Username={self.username}, Email={self.email}, Is Admin={self.is_admin})"

    @classmethod
    def get_user_by_username(cls, username: str):
        if not username:
            return None
        return (
            db.session.query(cls)
            .filter(func.lower(cls.username) == username.lower())
            .first()
        )

    @classmethod
    def get_user_by_email(cls, email: str):
        if not email:
            return None
        return (
            db.session.query(cls)
            .filter(func.lower(cls.email) == email.lower())
            .first()
        )

    @classmethod
    def get_all_users(cls) -> list:
        return db.session.query(cls).all()
