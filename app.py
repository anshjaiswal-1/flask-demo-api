import os 
import logging
from flask import Flask, jsonify
from routes.sites import sites_bp
from werkzeug.exceptions import HTTPException

def create_app():
    app = Flask(__name__)
    import os
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    app.config.update({
    "SITES_DATA": os.path.join(BASE_DIR, "data", "sites.json"),
    "CONFIG_FILE": os.path.join(BASE_DIR, "config.json")
})

    # Configure application logging
    app.logger.setLevel(logging.INFO)

    # Register the Sites Blueprint
    app.register_blueprint(sites_bp)

    # Home route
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