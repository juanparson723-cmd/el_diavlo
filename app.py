from flask import Flask
from config import Config
from extensions import db

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)

    from models import User, Denuncia  
    from routes import main
    app.register_blueprint(main)

    
    with app.app_context():
        db.create_all()
        print("Tablas creadas o ya existen")

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
