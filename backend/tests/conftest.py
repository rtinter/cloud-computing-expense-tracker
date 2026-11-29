"""Fixtures shared by all test files in this directory.

pytest loads conftest.py automatically, so the test files use these fixtures
without importing them. Keeping them here avoids copying the same reset logic
into every test file. See the pytest docs, section "conftest.py: sharing
fixtures across multiple files":
https://docs.pytest.org/en/stable/reference/fixtures.html#conftest-py-sharing-fixtures-across-multiple-files
"""

import pytest

from app.repositories import categories as categories_repo
from app.repositories import expenses as expenses_repo

SEED_CATEGORIES = list(categories_repo.categories)
SEED_CATEGORY_NEXT_ID = categories_repo.next_id
SEED_EXPENSES = list(expenses_repo.expenses)
SEED_EXPENSE_NEXT_ID = expenses_repo.next_id


@pytest.fixture(autouse=True)
def reset_categories():
    """Restore the seed categories before every test."""
    categories_repo.categories.clear()
    categories_repo.categories.extend(
        category.model_copy() for category in SEED_CATEGORIES
    )
    categories_repo.next_id = SEED_CATEGORY_NEXT_ID


@pytest.fixture(autouse=True)
def reset_expenses():
    """Restore the seed expenses before every test."""
    expenses_repo.expenses.clear()
    expenses_repo.expenses.extend(expense.model_copy() for expense in SEED_EXPENSES)
    expenses_repo.next_id = SEED_EXPENSE_NEXT_ID
