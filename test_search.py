from fastapi.testclient import TestClient
from app.main import app


def test_search():
    result = TestClient(app).get("/search", params={"q": "password"}).json()
    assert [d["id"] for d in result] == ["S-1"]
