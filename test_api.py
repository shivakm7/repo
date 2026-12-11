from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health():
    assert client.get("/health").json() == {"status": "ok"}


def test_rank_orders_by_risk():
    body = [{"name": "A", "active_users": 100, "servers": 50},
            {"name": "B", "active_users": 900, "servers": 10}]
    assert [c["name"] for c in client.post("/rank", json=body).json()] == ["B", "A"]


def test_rejects_negative():
    body = [{"name": "A", "active_users": -1, "servers": 1}]
    assert client.post("/rank", json=body).status_code == 422
