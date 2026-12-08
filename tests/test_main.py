


from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def test_home_endpoint():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Enterprise AI Platform is running"
    }


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "healthy"
    }


def test_api_documentation():
    response = client.get("/openapi.json")

    assert response.status_code == 200
    assert response.json()["info"]["title"] == "Enterprise AI Platform"


def test_api_routers_registered():
    paths = app.openapi()["paths"]

    assert any(path.startswith("/tenants") for path in paths)
    assert any(path.startswith("/auth") for path in paths)
    assert "/records/" in paths