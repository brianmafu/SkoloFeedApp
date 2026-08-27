import os
os.environ["DATABASE_URL"] = "sqlite:///./test_skolofeed.db"
from fastapi.testclient import TestClient
from app.main import app


def test_health():
    with TestClient(app) as client:
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json()["status"] == "ok"


def test_feed_is_available():
    with TestClient(app) as client:
        response = client.get("/api/v1/posts?status=published")
        assert response.status_code == 200
        assert response.json()["total"] >= 1
