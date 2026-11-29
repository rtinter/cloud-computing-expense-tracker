from datetime import date
from decimal import Decimal

from app.models import Expense, ExpenseCreate

next_id = 6

expenses: list[Expense] = [
    Expense(
        id=1,
        amount=Decimal("20.99"),
        spent_on=date(2026, 11, 27),
        payee="REWE",
        description="Weekly groceries",
        category_id=1,
    ),
    Expense(
        id=2,
        amount=Decimal("850.00"),
        spent_on=date(2026, 11, 1),
        payee="Landlord",
        description="Rent November",
        category_id=2,
    ),
    Expense(
        id=3,
        amount=Decimal("65.40"),
        spent_on=date(2026, 11, 14),
        payee="Aral",
        description="Fuel",
        category_id=3,
    ),
    Expense(
        id=4,
        amount=Decimal("13.99"),
        spent_on=date(2026, 11, 5),
        payee="Netflix",
        description="Monthly subscription",
        category_id=5,
    ),
    Expense(
        id=5,
        amount=Decimal("42.00"),
        spent_on=date(2026, 11, 20),
        payee="Pizzeria Roma",
        category_id=None,
    ),
]


def list_expenses() -> list[Expense]:
    """Return all stored expenses."""
    return expenses


def find_expense_by_id(expense_id: int) -> Expense | None:
    """Return the expense with the given id or None if it does not exist."""
    for expense in expenses:
        if expense.id == expense_id:
            return expense
    return None


def add_expense(expense: ExpenseCreate) -> Expense:
    """Store a new expense under the next free id and return it."""
    global next_id
    new_expense = Expense(id=next_id, **expense.model_dump())
    expenses.append(new_expense)
    next_id += 1
    return new_expense


def replace_expense(expense_id: int, expense: ExpenseCreate) -> Expense | None:
    """Replace the stored expense with the given id or return None if missing."""
    for index, stored_expense in enumerate(expenses):
        if stored_expense.id == expense_id:
            replaced_expense = Expense(id=expense_id, **expense.model_dump())
            expenses[index] = replaced_expense
            return replaced_expense
    return None


def unassign_category(category_id: int) -> None:
    """Mark every expense of the given category as uncategorized."""
    for expense in expenses:
        if expense.category_id == category_id:
            expense.category_id = None


def delete_expense(expense_id: int) -> bool:
    """Remove the expense with the given id and report whether it existed."""
    for index, stored_expense in enumerate(expenses):
        if stored_expense.id == expense_id:
            expenses.pop(index)
            return True
    return False
