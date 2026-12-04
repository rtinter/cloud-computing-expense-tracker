from psycopg.rows import class_row

from app.database import connect
from app.models import CategoryTotal, Expense, ExpenseCreate


def list_expenses(category_id: int | None = None) -> list[Expense]:
    """Return all stored expenses or only those of the given category."""
    with connect() as conn:
        cursor = conn.cursor(row_factory=class_row(Expense))
        if category_id is None:
            return cursor.execute("SELECT * FROM expense ORDER BY id").fetchall()
        return cursor.execute(
            "SELECT * FROM expense WHERE category_id = %s ORDER BY id", (category_id,)
        ).fetchall()


def sum_by_category() -> list[CategoryTotal]:
    """Return the total amount per category, highest first."""
    with connect() as conn:
        cursor = conn.cursor(row_factory=class_row(CategoryTotal))
        return cursor.execute(
            "SELECT category.name AS category, SUM(expense.amount) AS total "
            "FROM expense LEFT JOIN category ON category.id = expense.category_id "
            "GROUP BY category.name ORDER BY total DESC"
        ).fetchall()


def find_expense_by_id(expense_id: int) -> Expense | None:
    """Return the expense with the given id or None if it does not exist."""
    with connect() as conn:
        cursor = conn.cursor(row_factory=class_row(Expense))
        return cursor.execute(
            "SELECT * FROM expense WHERE id = %s", (expense_id,)
        ).fetchone()


def add_expense(expense: ExpenseCreate) -> Expense:
    """Store a new expense and return it with its generated id."""
    with connect() as conn:
        cursor = conn.cursor(row_factory=class_row(Expense))
        return cursor.execute(
            "INSERT INTO expense (amount, spent_on, payee, description, category_id) "
            "VALUES (%(amount)s, %(spent_on)s, %(payee)s, %(description)s, "
            "%(category_id)s) "
            "RETURNING *",
            expense.model_dump(),
        ).fetchone()


def replace_expense(expense_id: int, expense: ExpenseCreate) -> Expense | None:
    """Replace the stored expense with the given id or return None if missing."""
    with connect() as conn:
        cursor = conn.cursor(row_factory=class_row(Expense))
        return cursor.execute(
            "UPDATE expense SET amount = %(amount)s, spent_on = %(spent_on)s, "
            "payee = %(payee)s, description = %(description)s, "
            "category_id = %(category_id)s "
            "WHERE id = %(id)s RETURNING *",
            {**expense.model_dump(), "id": expense_id},
        ).fetchone()


def delete_expense(expense_id: int) -> Expense | None:
    """Remove the expense with the given id and return it, or None if missing."""
    with connect() as conn:
        cursor = conn.cursor(row_factory=class_row(Expense))
        return cursor.execute(
            "DELETE FROM expense WHERE id = %s RETURNING *", (expense_id,)
        ).fetchone()
