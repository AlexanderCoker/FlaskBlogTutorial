# app/__init__.py
from flask import Flask
from app.models import db
from app.routes_reservations import reservations_bp


def create_app():
    app = Flask(__name__)

    # Basic config
    app.config["SECRET_KEY"] = "devsecretkey"
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///../reservations.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    # Init extensions
    db.init_app(app)

    # Register ONLY the reservation system blueprint on root
    app.register_blueprint(reservations_bp)  # no url_prefix → "/" is handled here

    # Make sure tables exist
    with app.app_context():
        db.create_all()

    return app
