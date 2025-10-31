"""
Emotion Detection App - Flask Application Factory
IBM AI Engineering Professional Certificate Final Project
"""

import logging
import os

from flask import Flask
from flask.logging import default_handler

from .config import Config
from .routes import register_routes


def create_app(config_class=Config):
    """Application factory pattern for Flask app creation."""
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Configure logging
    configure_logging(app)

    # Register routes
    register_routes(app)

    return app


def configure_logging(app):
    """Configure application logging."""
    if not app.debug and not app.testing:
        # Configure file logging for production
        if not os.path.exists("logs"):
            os.mkdir("logs")

        file_handler = logging.FileHandler("logs/emotion_app.log")
        file_handler.setFormatter(
            logging.Formatter(
                "%(asctime)s %(levelname)s: %(message)s [in %(pathname)s:%(lineno)d]"
            )
        )
        file_handler.setLevel(logging.INFO)
        app.logger.addHandler(file_handler)

        app.logger.setLevel(logging.INFO)
        app.logger.info("Emotion Detection App startup")

    # Remove default handler to avoid duplicate logs
    app.logger.removeHandler(default_handler)
