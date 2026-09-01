"""Test authentication endpoints."""
import pytest


def test_register_success(client):
    """Test successful user registration."""
    user_data = {
        "name": "New User",
        "email": "newuser@example.com",
        "password": "password123",
    }
    response = client.post("/auth/register", json=user_data)
    assert response.status_code == 200
    data = response.json()
    assert data["email"] == user_data["email"]
    assert data["name"] == user_data["name"]
    assert "id" in data


def test_register_duplicate_email(client, test_user):
    """Test registration with duplicate email fails."""
    user_data, _ = test_user
    duplicate_data = {
        "name": "Another User",
        "email": user_data["email"],
        "password": "password123",
    }
    response = client.post("/auth/register", json=duplicate_data)
    assert response.status_code == 400
    assert "already registered" in response.json()["detail"]


def test_login_success(client, test_user):
    """Test successful login."""
    user_data, _ = test_user
    login_data = {
        "email": user_data["email"],
        "password": user_data["password"],
    }
    response = client.post("/auth/login", json=login_data)
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"
    assert data["user"]["email"] == user_data["email"]


def test_login_invalid_credentials(client, test_user):
    """Test login with invalid credentials fails."""
    user_data, _ = test_user
    login_data = {
        "email": user_data["email"],
        "password": "wrongpassword",
    }
    response = client.post("/auth/login", json=login_data)
    assert response.status_code == 401
    assert "Invalid email or password" in response.json()["detail"]


def test_login_nonexistent_user(client):
    """Test login with non-existent user fails."""
    login_data = {
        "email": "nonexistent@example.com",
        "password": "password123",
    }
    response = client.post("/auth/login", json=login_data)
    assert response.status_code == 401
    assert "Invalid email or password" in response.json()["detail"]
