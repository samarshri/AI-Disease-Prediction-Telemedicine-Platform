from flask import Flask
from config import config
from app.extensions import db, migrate

def create_app(config_name):
    app = Flask(__name__)
    app.config.from_object(config[config_name])

    # Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)

    # Register Blueprints
    from app.api.auth import auth_bp
    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    
    from app.api.prediction import prediction_bp
    app.register_blueprint(prediction_bp, url_prefix='/api/predict')

    from app.api.telemedicine import telemedicine_bp
    app.register_blueprint(telemedicine_bp, url_prefix='/api/telemedicine')
    
    from app.api.main import main_bp
    app.register_blueprint(main_bp)




    return app
