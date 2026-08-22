from app import create_app


def test_index():
    client = create_app().test_client()
    response = client.get("/")

    assert response.status_code == 200
    assert response.json == {"service": "myapp", "status": "ok"}


def test_health():
    client = create_app().test_client()
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json["status"] == "healthy"


def test_metrics():
    client = create_app().test_client()
    response = client.get("/metrics")

    assert response.status_code == 200
    assert b"app_http_requests_total" in response.data
