from yaar.extensions import db
from yaar.models.device import Device


class Site(db.Model):
    __tablename__ = "sites"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(64), unique=True, nullable=False)
    location = db.Column(db.String(128), nullable=True)
    address = db.Column(db.String(256), nullable=True)
    contact_name = db.Column(db.String(64), nullable=True)
    contact_email = db.Column(db.String(128), nullable=True)
    contact_phone = db.Column(db.String(32), nullable=True)
    description = db.Column(db.String(256), nullable=True)
    devices = db.relationship("Device", backref="site")
    elements = db.relationship(
        "SiteElement",
        back_populates="site",
        cascade="all, delete-orphan",
    )
    remarks = db.Column(db.String(256), nullable=True)
    building = db.Column(db.String(64), nullable=True)
    cabinet = db.Column(db.String(64), nullable=True)
    rack = db.Column(db.String(64), nullable=True)

    def __repr__(self):
        return (
            f"Id={self.id}, Name={self.name}, Location={self.location}, "
            f"Description={self.description})"
        )

    @classmethod
    def get_all_sites(cls) -> list:
        return db.session.query(cls).all()

    @classmethod
    def get_site_devices(cls, site_id: int) -> list:
        return db.session.query(Device).filter_by(site_id=site_id).all()


class SiteElement(db.Model):
    __tablename__ = "site_elements"
    id = db.Column(db.Integer, primary_key=True)
    site_id = db.Column(db.Integer, db.ForeignKey("sites.id"), nullable=False)
    parent_id = db.Column(db.Integer, db.ForeignKey("site_elements.id"), nullable=True)
    name = db.Column(db.String(64), nullable=False)
    element_type = db.Column(db.String(24), nullable=False)
    description = db.Column(db.String(256), nullable=True)

    site = db.relationship("Site", back_populates="elements")
    parent = db.relationship(
        "SiteElement",
        remote_side=[id],
        back_populates="children",
    )
    children = db.relationship(
        "SiteElement",
        back_populates="parent",
        cascade="all, delete-orphan",
    )
    devices = db.relationship("Device", back_populates="site_element")

    def __repr__(self):
        return (
            f"Id={self.id}, Name={self.name}, "
            f"Type={self.element_type}, Site={self.site_id})"
        )
