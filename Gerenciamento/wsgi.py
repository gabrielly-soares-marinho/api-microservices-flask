from flask import Flask
from flasgger import Swagger
from app import bp as gerenciamento_bp


def create_app():
    app = Flask(__name__)
    app.register_blueprint(gerenciamento_bp)
    Swagger(app)
    return app

app = create_app()
