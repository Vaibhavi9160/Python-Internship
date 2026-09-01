import sys
from pathlib import Path

import pytest

# Add the week9 project folder to Python's import path
ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR))

from tasks import create_app
from tasks.models import db


@pytest.fixture
def app():
    app = create_app()

    app.config["TESTING"] = True

    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def auth_headers(client):
    client.post(
        "/api/auth/register",
        json={
            "username": "testuser",
            "email": "testuser@example.com",
            "password": "SecurePass123"
        }
    )

    response = client.post(
        "/api/auth/login",
        json={
            "email": "testuser@example.com",
            "password": "SecurePass123"
        }
    )

    token = response.get_json()["data"]["access_token"]

    return {
        "Authorization": f"Bearer {token}"
    }