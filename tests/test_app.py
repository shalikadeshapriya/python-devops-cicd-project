
from app import app


def test_home():
    client = app.test_client()
    response = client.get("/")

    assert response.status_code == 200
    assert response.json["status"] == "Application is running"


def test_health():
    client = app.test_client()
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json["status"] == "UP"


def test_home_content_type():
    client = app.test_client()
    response = client.get("/")

    assert response.content_type == "application/json"


def test_health_content_type():
    client = app.test_client()
    response = client.get("/health")

    assert response.content_type == "application/json"


def test_invalid_route():
    client = app.test_client()
    response = client.get("/invalid")

    assert response.status_code == 404
