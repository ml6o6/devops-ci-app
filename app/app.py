"""HTTP application for verifying a CI pipeline."""

from flask import Flask, jsonify


def create_app():
    """Create and configure an application instance."""
    application = Flask(__name__)

    @application.get("/health")
    def health():
        """Return the result of a basic health check."""
        return jsonify(status="ok")

    @application.get("/")
    def index():
        """Return service information."""
        return jsonify(
            service="devops-ci-app",
            version="1.1.0-smirnov",
            status="running",
        )

    return application


app = create_app()
