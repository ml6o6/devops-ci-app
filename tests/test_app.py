"""Unit tests for the HTTP interface."""

import pytest

from app import create_app


@pytest.fixture()
def client():
    """Create an isolated Flask test client."""
    app = create_app()
    app.config.update(TESTING=True)
    with app.test_client() as test_client:
        yield test_client


def test_health(client):
    """Check the status code and body of the health endpoint."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_index(client):
    """Check the service information."""
    response = client.get("/")
    assert response.status_code == 200
    assert response.get_json() == {
        "service": "devops-ci-app",
        "version": "1.1.0-smirnov",
        "status": "running",
    }
