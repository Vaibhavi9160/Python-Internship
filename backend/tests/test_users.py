"""Test user endpoints."""
import pytest


def test_get_users(client):
    """Test getting all users."""
    response = client.get("/users/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_user_by_id(client, test_user):
    """Test getting a specific user."""
    _, user = test_user
    user_id = user["id"]
    response = client.get(f"/users/{user_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == user_id
    assert data["email"] == user["email"]


def test_get_user_not_found(client):
    """Test getting non-existent user."""
    response = client.get("/users/99999")
    assert response.status_code == 404
    assert "User not found" in response.json()["detail"]


def test_get_current_user(client, test_user_token):
    """Test getting current authenticated user."""
    token, _ = test_user_token
    headers = {"Authorization": f"Bearer {token}"}
    response = client.get("/users/me", headers=headers)
    assert response.status_code == 200
    data = response.json()
    assert "id" in data
    assert "email" in data


def test_get_current_user_unauthorized(client):
    """Test getting current user without token fails."""
    response = client.get("/users/me")
    assert response.status_code == 401


def test_update_user_own_profile(client, test_user_token):
    """Test updating own user profile."""
    token, user = test_user_token
    headers = {"Authorization": f"Bearer {token}"}
    update_data = {
        "name": "Updated Name",
    }
    response = client.put(f"/users/{user['id']}", json=update_data, headers=headers)
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Updated Name"


def test_update_user_others_profile(client, test_user_token):
    """Test updating another user's profile fails."""
    token1, user1 = test_user_token
    headers1 = {"Authorization": f"Bearer {token1}"}
    
    # Create a second user
    register_data = {"name": "User 2", "email": "user2@example.com", "password": "password123"}
    user2_response = client.post("/auth/register", json=register_data)
    other_user = user2_response.json()
    
    # Try to update other user's profile with first user's token
    update_data = {"name": "Hacked Name"}
    response = client.put(f"/users/{other_user['id']}", json=update_data, headers=headers1)
    assert response.status_code == 403
    assert "can only update your own profile" in response.json()["detail"]


def test_delete_user(client, test_user_token):
    """Test deleting own user account."""
    token, user = test_user_token
    headers = {"Authorization": f"Bearer {token}"}
    response = client.delete(f"/users/{user['id']}", headers=headers)
    assert response.status_code == 204
    
    # Verify user is deleted
    response = client.get(f"/users/{user['id']}")
    assert response.status_code == 404
