from flask_sqlalchemy import SQLAlchemy
db = SQLAlchemy()

class Item(db.Model):
    __tablename__ = "doctors"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column("name", db.String(50), nullable=False)
    def to_dict(self):
        return {"name": self.name, "id": self.id}
