
from models import db


class Site(db.Model):
    __tablename__ = "sites"

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)

    rayze_id = db.Column(
        db.String(50),
        unique=True,
        nullable=False
    )

    site = db.Column(db.String(255), nullable=False)
    country = db.Column(db.String(100), nullable=False)
    status = db.Column(db.String(50), nullable=False)

    def __repr__(self):
        return f"<Site {self.rayze_id}: {self.site}>"
