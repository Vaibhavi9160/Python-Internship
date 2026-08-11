def test_get_users(client, auth_headers):
    response = client.get(
        "/api/users",
        headers=auth_headers
    )

    assert response.status_code == 200

    data = response.get_json()

    assert data["status"] == "success"
    assert "users" in data["data"]


def test_get_user(client, auth_headers):
    response = client.get(
        "/api/users/1",
        headers=auth_headers
    )

    assert response.status_code == 200

    data = response.get_json()

    assert data["status"] == "success"
    assert data["data"]["user"]["id"] == 1


def test_update_user(client, auth_headers):
    response = client.put(
        "/api/users/1",
        headers=auth_headers,
        json={
            "username": "updateduser"
        }
    )

    assert response.status_code in [200, 403]

    if response.status_code == 200:
        data = response.get_json()
        assert data["status"] == "success"