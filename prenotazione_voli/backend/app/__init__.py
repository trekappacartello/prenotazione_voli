from flask import Flask
from flask_cors import CORS
from app.routes.voli import voli_bp

def create_app():
    app = Flask(__name__)
    CORS(app)
    app.register_blueprint(voli_bp)
    return app