"""Fixtures shared by all test files in this directory.

pytest loads conftest.py automatically, so the test files use these fixtures
without importing them. Keeping them here avoids copying the same reset logic
into every test file. See the pytest docs, section "conftest.py: sharing
fixtures across multiple files":
https://docs.pytest.org/en/stable/reference/fixtures.html#conftest-py-sharing-fixtures-across-multiple-files
"""

import pytest

from app.models import Category
from app.repositories import categories as categories_repo


@pytest.fixture(autouse=True)
def reset_categories():
    """Restore the seed categories before every test."""
    categories_repo.categories.clear()
    categories_repo.categories.extend(
        [
            Category(id=1, name="Groceries"),
            Category(id=2, name="Rent"),
            Category(id=3, name="Transport"),
        ]
    )
    categories_repo.next_id = 4
