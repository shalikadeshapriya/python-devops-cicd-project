
from app import app


def test_home():
    # Create a test client
    client = app.test_client()

    # Send GET request to home endpoint
    response = client.get("/")

    # Check response
    assert response.status_code == 200
    assert response.json["status"] == "Application is running"


def test_health():
    client = app.test_client()

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json["status"] == "DOWN"
