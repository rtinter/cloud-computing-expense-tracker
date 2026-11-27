from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_list_categories_returns_seed_data():
    """The seed data contains exactly three categories."""
    response = client.get("/categories/")
    assert response.status_code == 200
    assert len(response.json()) == 3
