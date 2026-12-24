import os 
import logging
from flask import Flask, jsonify
from routes.sites import sites_bp
from werkzeug.exceptions import HTTPException
from models import db 

def create_app(test_config=None):
    app = Flask(__name__)

    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

    # Application configuration
    app.config.update({
        "CONFIG_FILE": os.path.join(BASE_DIR, "config.json"),

        "SQLALCHEMY_DATABASE_URI": (
            f"sqlite:///{os.path.join(BASE_DIR, 'flask_demo.db')}"
        ),
        "SQLALCHEMY_TRACK_MODIFICATIONS": False
    })

    if test_config:
        app.config.update(test_config)
    db.init_app(app)
    
    from models.site import Site

    # Configure application logging
    app.logger.setLevel(logging.INFO)

    # Register the Sites Blueprint
    app.register_blueprint(sites_bp)


    # Home routes
    @app.route("/")
    def home():
        app.logger.info("Home route accessed")
        return "Welcome to ClinOps Demo API"

    # Health check route
    @app.route("/health", methods=["GET"])
    def health_check():
        app.logger.info("Health check route accessed")
        return jsonify({
            "status": "healthy",
            "message": "API is running fine"
        })

    # Handle HTTP exceptions
    @app.errorhandler(HTTPException)
    def handle_http_exception(error):
        return jsonify({
            "status": "error",
            "message": error.description,
            "code": error.code
        }), error.code

    # Handle unexpected exceptions
    @app.errorhandler(Exception)
    def handle_exception(error):
        app.logger.exception("Unexpected app error")

        return jsonify({
            "status": "error",
            "message": "An unexpected error occurred",
            "code": 500
        }), 500

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)