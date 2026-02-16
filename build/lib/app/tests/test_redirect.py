from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_redirect_not_found():
    response = client.get("/unknown")
    assert response.status_code == 404
