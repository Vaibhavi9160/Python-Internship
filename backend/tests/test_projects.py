"""Test project endpoints."""
import pytest


def test_create_project(client, test_user_token):
    """Test creating a project."""
    token, _ = test_user_token
    headers = {"Authorization": f"Bearer {token}"}
    project_data = {
        "name": "Test Project",
        "description": "A test project",
    }
    response = client.post("/projects/", json=project_data, headers=headers)
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == project_data["name"]
    assert data["description"] == project_data["description"]
    assert "id" in data


def test_create_project_unauthorized(client):
    """Test creating project without authentication fails."""
    project_data = {
        "name": "Test Project",
        "description": "A test project",
    }
    response = client.post("/projects/", json=project_data)
    assert response.status_code == 401


def test_get_projects(client, test_user_token):
    """Test getting all projects."""
    token, _ = test_user_token
    headers = {"Authorization": f"Bearer {token}"}
    
    # Create a project first
    project_data = {"name": "Test Project", "description": "A test project"}
    client.post("/projects/", json=project_data, headers=headers)
    
    response = client.get("/projects/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_project_by_id(client, test_user_token):
    """Test getting a specific project."""
    token, _ = test_user_token
    headers = {"Authorization": f"Bearer {token}"}
    
    # Create a project
    project_data = {"name": "Test Project", "description": "A test project"}
    create_response = client.post("/projects/", json=project_data, headers=headers)
    project_id = create_response.json()["id"]
    
    response = client.get(f"/projects/{project_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == project_id
    assert data["name"] == project_data["name"]


def test_get_project_not_found(client):
    """Test getting non-existent project."""
    response = client.get("/projects/99999")
    assert response.status_code == 404
    assert "Project not found" in response.json()["detail"]


def test_update_project_owner(client, test_user_token):
    """Test updating a project as owner."""
    token, _ = test_user_token
    headers = {"Authorization": f"Bearer {token}"}
    
    # Create a project
    project_data = {"name": "Test Project", "description": "A test project"}
    create_response = client.post("/projects/", json=project_data, headers=headers)
    project_id = create_response.json()["id"]
    
    # Update it
    update_data = {"name": "Updated Project", "description": "Updated description"}
    response = client.put(f"/projects/{project_id}", json=update_data, headers=headers)
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Updated Project"


def test_update_project_non_owner(client, test_user_token):
    """Test updating project as non-owner fails."""
    token1, user1 = test_user_token
    headers1 = {"Authorization": f"Bearer {token1}"}
    
    # Create a project with user1
    project_data = {"name": "Test Project", "description": "A test project"}
    create_response = client.post("/projects/", json=project_data, headers=headers1)
    project_id = create_response.json()["id"]
    
    # Create user2 and get token
    register_data = {"name": "User 2", "email": "user2@example.com", "password": "password123"}
    client.post("/auth/register", json=register_data)
    token2_response = client.post("/auth/login", json={"email": "user2@example.com", "password": "password123"})
    token2 = token2_response.json()["access_token"]
    headers2 = {"Authorization": f"Bearer {token2}"}
    
    update_data = {"name": "Hacked Project"}
    response = client.put(f"/projects/{project_id}", json=update_data, headers=headers2)
    assert response.status_code == 403
    assert "do not have permission" in response.json()["detail"]


def test_delete_project_owner(client, test_user_token):
    """Test deleting a project as owner."""
    token, _ = test_user_token
    headers = {"Authorization": f"Bearer {token}"}
    
    # Create a project
    project_data = {"name": "Test Project", "description": "A test project"}
    create_response = client.post("/projects/", json=project_data, headers=headers)
    project_id = create_response.json()["id"]
    
    # Delete it
    response = client.delete(f"/projects/{project_id}", headers=headers)
    assert response.status_code == 204
    
    # Verify it's deleted
    response = client.get(f"/projects/{project_id}")
    assert response.status_code == 404
