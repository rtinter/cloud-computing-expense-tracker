import pytest

from app.database import connect

SEED_CATEGORIES = ["Groceries", "Rent", "Car", "Insurance", "Streaming"]


@pytest.fixture(autouse=True)
def reset_database():
    """Empty all tables and insert the seed categories before every test."""
    with connect() as conn:
        conn.execute("TRUNCATE expense, category RESTART IDENTITY")
        for name in SEED_CATEGORIES:
            conn.execute("INSERT INTO category (name) VALUES (%s)", (name,))
