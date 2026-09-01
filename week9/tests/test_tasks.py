def test_create_task(client, auth_headers):
    response = client.post(
        "/api/tasks",
        headers=auth_headers,
        json={
            "title": "Test Task",
            "description": "Testing task creation",
            "status": "pending",
            "priority": "high",
            "category": "testing",
            "due_date": "2026-08-30"
        }
    )

    assert response.status_code == 201

    data = response.get_json()

    assert data["status"] == "success"
    assert data["message"] == "Task created successfully"
    assert data["data"]["task"]["title"] == "Test Task"


def test_get_tasks(client, auth_headers):
    client.post(
        "/api/tasks",
        headers=auth_headers,
        json={
            "title": "Test Task",
            "description": "Testing",
            "status": "pending",
            "priority": "high",
            "category": "testing",
            "due_date": "2026-08-30"
        }
    )

    response = client.get(
        "/api/tasks",
        headers=auth_headers
    )

    assert response.status_code == 200

    data = response.get_json()

    assert data["status"] == "success"
    assert "tasks" in data["data"]
    assert len(data["data"]["tasks"]) >= 1


def test_get_single_task(client, auth_headers):
    create_response = client.post(
        "/api/tasks",
        headers=auth_headers,
        json={
            "title": "Single Task",
            "description": "Testing single task",
            "status": "pending",
            "priority": "medium",
            "category": "testing",
            "due_date": "2026-08-30"
        }
    )

    task_id = create_response.get_json()["data"]["task"]["id"]

    response = client.get(
        f"/api/tasks/{task_id}",
        headers=auth_headers
    )

    assert response.status_code == 200

    data = response.get_json()

    assert data["status"] == "success"
    assert data["data"]["task"]["id"] == task_id


def test_update_task(client, auth_headers):
    create_response = client.post(
        "/api/tasks",
        headers=auth_headers,
        json={
            "title": "Old Task",
            "description": "Old description",
            "status": "pending",
            "priority": "medium",
            "category": "testing",
            "due_date": "2026-08-30"
        }
    )

    task_id = create_response.get_json()["data"]["task"]["id"]

    response = client.put(
        f"/api/tasks/{task_id}",
        headers=auth_headers,
        json={
            "title": "Updated Task",
            "description": "Updated description",
            "status": "in_progress",
            "priority": "low",
            "category": "development",
            "due_date": "2026-09-01"
        }
    )

    assert response.status_code == 200

    data = response.get_json()

    assert data["status"] == "success"
    assert data["message"] == "Task updated successfully"
    assert data["data"]["task"]["title"] == "Updated Task"
    assert data["data"]["task"]["status"] == "in_progress"


def test_delete_task(client, auth_headers):
    create_response = client.post(
        "/api/tasks",
        headers=auth_headers,
        json={
            "title": "Delete Task",
            "description": "Testing deletion",
            "status": "pending",
            "priority": "low",
            "category": "testing",
            "due_date": "2026-08-30"
        }
    )

    task_id = create_response.get_json()["data"]["task"]["id"]

    response = client.delete(
        f"/api/tasks/{task_id}",
        headers=auth_headers
    )

    assert response.status_code in [200, 204]