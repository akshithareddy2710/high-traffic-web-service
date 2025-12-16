from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "UP"}

def test_process():
    response = client.post(
        "/process",
        json={"items": ["a", "b", "c"]}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["processed_count"] == 3
    assert data["status"] == "success"
