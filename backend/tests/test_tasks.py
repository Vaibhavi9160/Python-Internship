"""Test task endpoints."""
import pytest


def test_create_task(client, test_user_token):
    """Test creating a task."""
    token, _ = test_user_token
    headers = {"Authorization": f"Bearer {token}"}
    
    # Create a project first
    project_data = {"name": "Test Project", "description": "A test project"}
    project_response = client.post("/projects/", json=project_data, headers=headers)
    project_id = project_response.json()["id"]
    
    # Create a task
    task_data = {
        "title": "Test Task",
        "description": "A test task",
        "status": "todo",
        "project_id": project_id,
    }
    response = client.post("/tasks/", json=task_data, headers=headers)
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == task_data["title"]
    assert data["status"] == "todo"
    assert data["project_id"] == project_id


def test_create_task_invalid_status(client, test_user_token):
    """Test creating task with invalid status fails."""
    token, _ = test_user_token
    headers = {"Authorization": f"Bearer {token}"}
    
    # Create a project first
    project_data = {"name": "Test Project", "description": "A test project"}
    project_response = client.post("/projects/", json=project_data, headers=headers)
    project_id = project_response.json()["id"]
    
    # Create a task with invalid status
    task_data = {
        "title": "Test Task",
        "description": "A test task",
        "status": "invalid_status",
        "project_id": project_id,
    }
    response = client.post("/tasks/", json=task_data, headers=headers)
    assert response.status_code == 400
    assert "Status must be one of" in response.json()["detail"]


def test_get_tasks(client, test_user_token):
    """Test getting all tasks."""
    response = client.get("/tasks/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_task_by_id(client, test_user_token):
    """Test getting a specific task."""
    token, _ = test_user_token
    headers = {"Authorization": f"Bearer {token}"}
    
    # Create a project and task
    project_data = {"name": "Test Project", "description": "A test project"}
    project_response = client.post("/projects/", json=project_data, headers=headers)
    project_id = project_response.json()["id"]
    
    task_data = {
        "title": "Test Task",
        "description": "A test task",
        "status": "todo",
        "project_id": project_id,
    }
    task_response = client.post("/tasks/", json=task_data, headers=headers)
    task_id = task_response.json()["id"]
    
    response = client.get(f"/tasks/{task_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == task_id
    assert data["title"] == task_data["title"]


def test_get_task_not_found(client):
    """Test getting non-existent task."""
    response = client.get("/tasks/99999")
    assert response.status_code == 404
    assert "Task not found" in response.json()["detail"]


def test_update_task(client, test_user_token):
    """Test updating a task."""
    token, _ = test_user_token
    headers = {"Authorization": f"Bearer {token}"}
    
    # Create a project and task
    project_data = {"name": "Test Project", "description": "A test project"}
    project_response = client.post("/projects/", json=project_data, headers=headers)
    project_id = project_response.json()["id"]
    
    task_data = {
        "title": "Test Task",
        "description": "A test task",
        "status": "todo",
        "project_id": project_id,
    }
    task_response = client.post("/tasks/", json=task_data, headers=headers)
    task_id = task_response.json()["id"]
    
    # Update the task
    update_data = {
        "title": "Updated Task",
        "status": "in_progress",
    }
    response = client.put(f"/tasks/{task_id}", json=update_data, headers=headers)
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Updated Task"
    assert data["status"] == "in_progress"


def test_update_task_invalid_status(client, test_user_token):
    """Test updating task with invalid status fails."""
    token, _ = test_user_token
    headers = {"Authorization": f"Bearer {token}"}
    
    # Create a project and task
    project_data = {"name": "Test Project", "description": "A test project"}
    project_response = client.post("/projects/", json=project_data, headers=headers)
    project_id = project_response.json()["id"]
    
    task_data = {
        "title": "Test Task",
        "description": "A test task",
        "status": "todo",
        "project_id": project_id,
    }
    task_response = client.post("/tasks/", json=task_data, headers=headers)
    task_id = task_response.json()["id"]
    
    # Update with invalid status
    update_data = {
        "status": "invalid_status",
    }
    response = client.put(f"/tasks/{task_id}", json=update_data, headers=headers)
    assert response.status_code == 400
    assert "Status must be one of" in response.json()["detail"]


def test_delete_task(client, test_user_token):
    """Test deleting a task."""
    token, _ = test_user_token
    headers = {"Authorization": f"Bearer {token}"}
    
    # Create a project and task
    project_data = {"name": "Test Project", "description": "A test project"}
    project_response = client.post("/projects/", json=project_data, headers=headers)
    project_id = project_response.json()["id"]
    
    task_data = {
        "title": "Test Task",
        "description": "A test task",
        "status": "todo",
        "project_id": project_id,
    }
    task_response = client.post("/tasks/", json=task_data, headers=headers)
    task_id = task_response.json()["id"]
    
    # Delete the task
    response = client.delete(f"/tasks/{task_id}", headers=headers)
    assert response.status_code == 204
    
    # Verify it's deleted
    response = client.get(f"/tasks/{task_id}")
    assert response.status_code == 404


def test_get_tasks_by_project(client, test_user_token):
    """Test getting tasks filtered by project."""
    token, _ = test_user_token
    headers = {"Authorization": f"Bearer {token}"}
    
    # Create two projects
    project1_data = {"name": "Project 1", "description": "First project"}
    project1_response = client.post("/projects/", json=project1_data, headers=headers)
    project1_id = project1_response.json()["id"]
    
    project2_data = {"name": "Project 2", "description": "Second project"}
    project2_response = client.post("/projects/", json=project2_data, headers=headers)
    project2_id = project2_response.json()["id"]
    
    # Create tasks in both projects
    task1_data = {
        "title": "Task 1",
        "description": "Task in project 1",
        "status": "todo",
        "project_id": project1_id,
    }
    client.post("/tasks/", json=task1_data, headers=headers)
    
    task2_data = {
        "title": "Task 2",
        "description": "Task in project 2",
        "status": "todo",
        "project_id": project2_id,
    }
    client.post("/tasks/", json=task2_data, headers=headers)
    
    # Get tasks for project 1
    response = client.get(f"/tasks/?project_id={project1_id}")
    assert response.status_code == 200
    tasks = response.json()
    assert len(tasks) >= 1
    assert all(task["project_id"] == project1_id for task in tasks)
