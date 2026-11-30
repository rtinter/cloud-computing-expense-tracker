from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_list_categories_returns_seed_data():
    """The seed data contains exactly five categories."""
    response = client.get("/categories/")
    body = response.json()
    assert response.status_code == 200
    assert len(body) == 5


def test_get_category_returns_200():
    """An existing category can be fetched by its id."""
    response = client.get("/categories/2")
    body = response.json()
    assert response.status_code == 200
    assert body["name"] == "Rent"


def test_get_missing_category_returns_404():
    """An unknown category id answers 404."""
    response = client.get("/categories/99")
    assert response.status_code == 404


def test_create_category_returns_201():
    """A new category gets the next free id."""
    response = client.post("/categories/", json={"name": "Fun"})
    body = response.json()
    assert response.status_code == 201
    assert body["id"] == 6
    assert body["name"] == "Fun"


def test_create_duplicate_category_returns_409():
    """A category name can only be used once."""
    response = client.post("/categories/", json={"name": "Rent"})
    assert response.status_code == 409


def test_create_category_with_empty_name_returns_422():
    """An empty name is rejected by the model validation."""
    response = client.post("/categories/", json={"name": ""})
    assert response.status_code == 422


def test_replace_category_returns_200():
    """A category can be renamed."""
    response = client.put("/categories/1", json={"name": "Food"})
    body = response.json()
    assert response.status_code == 200
    assert body["name"] == "Food"


def test_replace_category_with_taken_name_returns_409():
    """A category cannot be renamed to the name of another category."""
    response = client.put("/categories/1", json={"name": "Rent"})
    assert response.status_code == 409


def test_replace_missing_category_returns_404():
    """Renaming an unknown category answers 404."""
    response = client.put("/categories/99", json={"name": "Fun"})
    assert response.status_code == 404


def test_delete_category_returns_204():
    """A deleted category is gone afterwards."""
    response = client.delete("/categories/3")
    assert response.status_code == 204
    assert client.get("/categories/3").status_code == 404


def test_delete_missing_category_returns_404():
    """Deleting an unknown category answers 404."""
    response = client.delete("/categories/99")
    assert response.status_code == 404
