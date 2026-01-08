from flask import Blueprint, session, render_template, request, redirect, url_for, flash
from models import User, Denuncia
from extensions import db
from functools import wraps

main = Blueprint("main", __name__)


def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if "user_id" not in session:
            return redirect(url_for("main.index"))
        return f(*args, **kwargs)
    return decorated



@main.route("/", methods=["GET"])
def index():
    return render_template("index.html")


@main.route("/register", methods=["POST"])
def register():
    username = request.form["usuario"]
    password = request.form["password"]

    if User.query.filter_by(username=username).first():
        flash("El usuario ya existe")
        return redirect(url_for("main.index"))

    user = User(username=username)
    user.set_password(password)

    db.session.add(user)
    db.session.commit()

    flash("Cuenta creada correctamente")
    return redirect(url_for("main.index"))



@main.route("/login", methods=["POST"])
def login():
    username = request.form["usuario"]
    password = request.form["password"]

    user = User.query.filter_by(username=username).first()

    if user and user.check_password(password):
        session["user_id"] = user.id
        return redirect(url_for("main.home"))

    flash("Usuario o contraseña incorrectos")
    return redirect(url_for("main.index"))




@main.route("/home")
def home():
    return render_template("home.html")



@main.route("/invitado")
def invitado():
    session.clear()
    session["guest"] = True
    return redirect(url_for("main.home"))


@main.route("/cosa")
def que_es():
    return render_template("cosa.html")

@main.route("/cosa2")
def caracteristicas():
    return render_template("cosa2.html")

@main.route("/cosa3")
def tipos():
    return render_template("cosa3.html")

@main.route("/cosa4")
def ejemplos():
    return render_template("cosa4.html")

@main.route("/cosa5")
@login_required
def juegos():
    return render_template("cosa5.html")

@main.route("/cosa6")
@login_required
def huella():
    denuncias = Denuncia.query.order_by(Denuncia.id.desc()).all()
    return render_template("cosa6.html", denuncias=denuncias)



@main.route("/denuncia", methods=["POST"])
@login_required
def denuncia():
    tipo = request.form.get("tipo")
    detalle = request.form.get("detalle", "")
    direccion = request.form.get("direccion")
    prioridad = request.form.get("prioridad")
    contacto = request.form.get("contacto", "Anónimo")

    nueva = Denuncia(
        user_id=session["user_id"],
        tipo=tipo,
        detalle=detalle,
        direccion=direccion,
        prioridad=prioridad,
        contacto=contacto
    )

    db.session.add(nueva)
    db.session.commit()

    flash("✅ Gracias por denunciar, se atenderá tu reporte")
    return redirect(url_for("main.huella"))



@main.route("/cosa7")
@login_required
def futuro():
    return render_template("cosa7.html")

@main.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("main.index"))


