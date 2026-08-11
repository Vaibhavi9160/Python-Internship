def test_register(client):
    response = client.post(
        "/api/auth/register",
        json={
            "username": "unique_test_user_123",
            "email": "unique_test_user_123@example.com",
            "password": "SecurePass123"
        }
    )

    assert response.status_code == 201

    data = response.get_json()

    assert data["status"] == "success"
    assert data["message"] == "User registered successfully"

    assert response.status_code == 201

    data = response.get_json()

    assert data["status"] == "success"
    assert data["message"] == "User registered successfully"


def test_login(client):
    client.post(
        "/api/auth/register",
        json={
            "username": "loginuser",
            "email": "loginuser@example.com",
            "password": "SecurePass123"
        }
    )

    response = client.post(
        "/api/auth/login",
        json={
            "email": "loginuser@example.com",
            "password": "SecurePass123"
        }
    )

    assert response.status_code == 200

    data = response.get_json()

    assert data["status"] == "success"
    assert data["message"] == "Login successful"
    assert "access_token" in data["data"]
    assert "refresh_token" in data["data"]


def test_invalid_login(client):
    response = client.post(
        "/api/auth/login",
        json={
            "email": "wrong@example.com",
            "password": "WrongPassword123"
        }
    )

    assert response.status_code == 401