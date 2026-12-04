from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)

REWE = {
    "amount": "20.99",
    "spent_on": "2026-11-27",
    "payee": "REWE",
    "category_id": 1,
}


def test_list_expenses_is_empty_at_start():
    """There are no expenses before a test creates one."""
    response = client.get("/expenses/")
    body = response.json()
    assert response.status_code == 200
    assert body == []


def test_list_expenses_filters_by_category():
    """The category filter only returns expenses of that category."""
    client.post("/expenses/", json=REWE)
    client.post("/expenses/", json={**REWE, "payee": "Netflix", "category_id": 5})
    response = client.get("/expenses/?category_id=1")
    body = response.json()
    assert response.status_code == 200
    assert len(body) == 1
    assert body[0]["payee"] == "REWE"


def test_create_expense_returns_201():
    """A new expense gets the next free id."""
    response = client.post("/expenses/", json=REWE)
    body = response.json()
    assert response.status_code == 201
    assert body["id"] == 1
    assert body["amount"] == "20.99"


def test_create_expense_without_category_returns_201():
    """An expense may be stored without a category."""
    response = client.post("/expenses/", json={**REWE, "category_id": None})
    body = response.json()
    assert response.status_code == 201
    assert body["category_id"] is None


def test_create_expense_with_unknown_category_returns_400():
    """An expense cannot refer to a category that does not exist."""
    response = client.post("/expenses/", json={**REWE, "category_id": 99})
    assert response.status_code == 400


def test_create_expense_with_negative_amount_returns_422():
    """A negative amount is rejected by the model validation."""
    response = client.post("/expenses/", json={**REWE, "amount": "-1"})
    assert response.status_code == 422


def test_get_expense_returns_200():
    """A stored expense can be fetched by its id."""
    expense_id = client.post("/expenses/", json=REWE).json()["id"]
    response = client.get(f"/expenses/{expense_id}")
    body = response.json()
    assert response.status_code == 200
    assert body["payee"] == "REWE"


def test_get_missing_expense_returns_404():
    """An unknown expense id answers 404."""
    response = client.get("/expenses/99")
    assert response.status_code == 404


def test_replace_expense_returns_200():
    """An expense can be replaced with new values."""
    expense_id = client.post("/expenses/", json=REWE).json()["id"]
    response = client.put(f"/expenses/{expense_id}", json={**REWE, "amount": "25.00"})
    body = response.json()
    assert response.status_code == 200
    assert body["amount"] == "25.00"


def test_replace_expense_with_unknown_category_returns_400():
    """A replaced expense cannot refer to a category that does not exist."""
    expense_id = client.post("/expenses/", json=REWE).json()["id"]
    response = client.put(f"/expenses/{expense_id}", json={**REWE, "category_id": 99})
    assert response.status_code == 400


def test_replace_missing_expense_returns_404():
    """Replacing an unknown expense answers 404."""
    response = client.put("/expenses/99", json=REWE)
    assert response.status_code == 404


def test_delete_expense_returns_204():
    """A deleted expense is gone afterwards."""
    expense_id = client.post("/expenses/", json=REWE).json()["id"]
    response = client.delete(f"/expenses/{expense_id}")
    assert response.status_code == 204
    assert client.get(f"/expenses/{expense_id}").status_code == 404


def test_delete_missing_expense_returns_404():
    """Deleting an unknown expense answers 404."""
    response = client.delete("/expenses/99")
    assert response.status_code == 404


def test_delete_category_uncategorizes_expenses():
    """Deleting a category keeps its expenses but removes the category from them."""
    expense_id = client.post("/expenses/", json=REWE).json()["id"]
    client.delete("/categories/1")
    response = client.get(f"/expenses/{expense_id}")
    body = response.json()
    assert response.status_code == 200
    assert body["category_id"] is None


def test_summary_sums_expenses_per_category():
    """Expenses of the same category are added up, highest total first."""
    client.post("/expenses/", json={**REWE, "amount": "20.00"})
    client.post("/expenses/", json={**REWE, "amount": "5.50"})
    client.post("/expenses/", json={**REWE, "amount": "10.00", "category_id": 5})
    response = client.get("/expenses/summary")
    body = response.json()
    assert response.status_code == 200
    assert body == [
        {"category": "Groceries", "total": "25.50"},
        {"category": "Streaming", "total": "10.00"},
    ]


def test_summary_lists_uncategorized_expenses():
    """Expenses without a category appear with category null."""
    client.post("/expenses/", json={**REWE, "category_id": None})
    response = client.get("/expenses/summary")
    body = response.json()
    assert response.status_code == 200
    assert body == [{"category": None, "total": "20.99"}]


def test_summary_is_empty_without_expenses():
    """Without expenses the summary is an empty list."""
    response = client.get("/expenses/summary")
    body = response.json()
    assert response.status_code == 200
    assert body == []
