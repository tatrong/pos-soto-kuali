from flask import Flask
from app.config import Config
from app.extensions import db, migrate, csrf

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)
    migrate.init_app(app, db)
    csrf.init_app(app)

    from app import models
    from app.routes.pos import pos_bp
    from app.routes.admin import admin_bp
    app.register_blueprint(pos_bp)
    app.register_blueprint(admin_bp)

    return app
