from fastapi import APIRouter, HTTPException

from app.models import Category, CategoryCreate
from app.repositories import categories as categories_repo
from app.repositories import expenses as expenses_repo

router = APIRouter()


@router.get(
    "/",
    response_model=list[Category],
    summary="List all categories",
    response_description="All stored categories",
)
def get_categories():
    """Return all categories."""
    return categories_repo.list_categories()


@router.get(
    "/{category_id}",
    response_model=Category,
    summary="Get a single category",
    response_description="The requested category",
    responses={404: {"description": "Category not found"}},
)
def get_category(category_id: int):
    """Return one category by its id."""
    category = categories_repo.find_category_by_id(category_id)
    if category is None:
        raise HTTPException(status_code=404, detail=f"Category {category_id} not found")
    return category


@router.post(
    "/",
    response_model=Category,
    status_code=201,
    summary="Create a category",
    response_description="The newly created category",
    responses={409: {"description": "A category with this name already exists"}},
)
def create_category(category: CategoryCreate):
    """Create a new category and return it."""
    if categories_repo.find_category_by_name(category.name) is not None:
        raise HTTPException(
            status_code=409, detail="A category with this name already exists"
        )
    return categories_repo.add_category(category)


@router.put(
    "/{category_id}",
    response_model=Category,
    summary="Replace a category",
    response_description="The updated category",
    responses={
        404: {"description": "Category not found"},
        409: {"description": "Another category already uses this name"},
    },
)
def replace_category(category_id: int, category: CategoryCreate):
    """Replace the name of an existing category."""
    existing_category = categories_repo.find_category_by_name(category.name)
    if existing_category is not None and existing_category.id != category_id:
        raise HTTPException(
            status_code=409, detail="Another category already uses this name"
        )
    replaced_category = categories_repo.replace_category(category_id, category)
    if replaced_category is None:
        raise HTTPException(status_code=404, detail=f"Category {category_id} not found")
    return replaced_category


@router.delete(
    "/{category_id}",
    status_code=204,
    summary="Delete a category",
    responses={404: {"description": "Category not found"}},
)
def delete_category(category_id: int):
    """Delete a category by its id; its expenses become uncategorized."""
    if categories_repo.delete_category(category_id) is None:
        raise HTTPException(status_code=404, detail=f"Category {category_id} not found")
    expenses_repo.unassign_category(category_id)
