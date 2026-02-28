from yaar.extensions import db


device_groups = db.Table(
    "device_groups",
    db.Column("device_id", db.Integer, db.ForeignKey("devices.id"), primary_key=True),
    db.Column("group_id", db.Integer, db.ForeignKey("groups.id"), primary_key=True),
)

device_scripts = db.Table(
    "device_scripts",
    db.Column("device_id", db.Integer, db.ForeignKey("devices.id"), primary_key=True),
    db.Column("script_id", db.Integer, db.ForeignKey("scripts.id"), primary_key=True),
)

group_scripts = db.Table(
    "group_scripts",
    db.Column("group_id", db.Integer, db.ForeignKey("groups.id"), primary_key=True),
    db.Column("script_id", db.Integer, db.ForeignKey("scripts.id"), primary_key=True),
)
