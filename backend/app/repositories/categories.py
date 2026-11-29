from psycopg.rows import class_row

from app.database import connect
from app.models import Category, CategoryCreate


def list_categories() -> list[Category]:
    """Return all stored categories."""
    with connect() as conn:
        cursor = conn.cursor(row_factory=class_row(Category))
        return cursor.execute("SELECT id, name FROM category ORDER BY id").fetchall()


def find_category_by_id(category_id: int) -> Category | None:
    """Return the category with the given id or None if it does not exist."""
    with connect() as conn:
        cursor = conn.cursor(row_factory=class_row(Category))
        return cursor.execute(
            "SELECT id, name FROM category WHERE id = %s", (category_id,)
        ).fetchone()


def find_category_by_name(name: str) -> Category | None:
    """Return the category with the given name or None if it does not exist."""
    with connect() as conn:
        cursor = conn.cursor(row_factory=class_row(Category))
        return cursor.execute(
            "SELECT id, name FROM category WHERE name = %s", (name,)
        ).fetchone()


def add_category(category: CategoryCreate) -> Category:
    """Store a new category and return it with its generated id."""
    with connect() as conn:
        cursor = conn.cursor(row_factory=class_row(Category))
        return cursor.execute(
            "INSERT INTO category (name) VALUES (%(name)s) RETURNING id, name",
            category.model_dump(),
        ).fetchone()


def replace_category(category_id: int, category: CategoryCreate) -> Category | None:
    """Replace the stored category with the given id or return None if missing."""
    with connect() as conn:
        cursor = conn.cursor(row_factory=class_row(Category))
        return cursor.execute(
            "UPDATE category SET name = %(name)s WHERE id = %(id)s RETURNING id, name",
            {**category.model_dump(), "id": category_id},
        ).fetchone()


def delete_category(category_id: int) -> Category | None:
    """Remove the category with the given id and return it, or None if missing."""
    with connect() as conn:
        cursor = conn.cursor(row_factory=class_row(Category))
        return cursor.execute(
            "DELETE FROM category WHERE id = %s RETURNING id, name", (category_id,)
        ).fetchone()
