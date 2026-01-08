from extensions import db
from werkzeug.security import generate_password_hash, check_password_hash


class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), unique=True, nullable=False)
    password_hash = db.Column(db.String(200), nullable=False)

    # Relación con denuncias
    denuncias = db.relationship("Denuncia", backref="usuario", lazy=True)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)


class Denuncia(db.Model):
    __tablename__ = "denuncias"

    id = db.Column(db.Integer, primary_key=True)

    # 🔐 quién denunció (obligatorio)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    
    tipo = db.Column(db.String(100), nullable=True)
    detalle = db.Column(db.String(100), nullable=True)
    direccion = db.Column(db.String(255), nullable=True)
    prioridad = db.Column(db.String(100), nullable=True)
    contacto = db.Column(db.String(100), nullable=True)
    

    fecha = db.Column(db.DateTime, default=db.func.now())


