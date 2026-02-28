from yaar.extensions import db
from yaar.models.associations import device_groups, group_scripts


class Group(db.Model):
    __tablename__ = "groups"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(64), unique=True, nullable=False)
    description = db.Column(db.String(256), nullable=True)
    devices = db.relationship("Device", secondary=device_groups, back_populates="groups")
    scripts = db.relationship("Script", secondary=group_scripts, back_populates="device_groups")

    def __repr__(self):
        return f"Id={self.id}, Name={self.name}, Description={self.description})"

    @classmethod
    def get_all_groups(cls) -> list:
        return db.session.query(cls).all()
