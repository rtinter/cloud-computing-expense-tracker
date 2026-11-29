from app.models import Category, CategoryCreate

next_id = 6

categories: list[Category] = [
    Category(id=1, name="Groceries"),
    Category(id=2, name="Rent"),
    Category(id=3, name="Car"),
    Category(id=4, name="Insurance"),
    Category(id=5, name="Streaming"),
]


def list_categories() -> list[Category]:
    """Return all stored categories."""
    return categories


def find_category_by_id(category_id: int) -> Category | None:
    """Return the category with the given id or None if it does not exist."""
    for category in categories:
        if category.id == category_id:
            return category
    return None


def find_category_by_name(name: str) -> Category | None:
    """Return the category with the given name or None if it does not exist."""
    for category in categories:
        if category.name == name:
            return category
    return None


def add_category(category: CategoryCreate) -> Category:
    """Store a new category under the next free id and return it."""
    global next_id
    new_category = Category(id=next_id, name=category.name)
    categories.append(new_category)
    next_id += 1
    return new_category


def replace_category(category_id: int, category: CategoryCreate) -> Category | None:
    """Replace the stored category with the given id or return None if missing."""
    for index, stored_category in enumerate(categories):
        if stored_category.id == category_id:
            replaced_category = Category(id=category_id, name=category.name)
            categories[index] = replaced_category
            return replaced_category
    return None


def delete_category(category_id: int) -> bool:
    """Remove the category with the given id and report whether it existed."""
    for index, stored_category in enumerate(categories):
        if stored_category.id == category_id:
            categories.pop(index)
            return True
    return False
