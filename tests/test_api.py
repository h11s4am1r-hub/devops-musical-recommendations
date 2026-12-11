from fastapi.testclient import TestClient

from app import app, similarity

client = TestClient(app)


def test_health():
    assert client.get("/health").json()["status"] == "ok"


def test_tracks():
    assert len(client.get("/tracks").json()) == 8
    assert client.get("/tracks/999").status_code == 404


def test_recommendations():
    response = client.get("/recommendations/1?limit=2")
    assert response.status_code == 200
    items = response.json()
    assert len(items) == 2
    assert items[0]["id"] == 3
    assert all(item["id"] != 1 for item in items)
    assert items[0]["score"] >= items[1]["score"]


def test_invalid_requests():
    assert client.get("/recommendations/999").status_code == 404
    assert client.get("/recommendations/1?limit=0").status_code == 422


def test_similarity():
    assert similarity([1, 0], [1, 0]) == 1
    assert similarity([1, 0], [0, 1]) == 0
    assert similarity([0, 0], [1, 0]) == 0


def test_metrics():
    client.get("/health")
    assert "music_http_requests_total" in client.get("/metrics").text
