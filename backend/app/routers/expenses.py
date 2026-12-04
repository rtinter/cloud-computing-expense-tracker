from fastapi import APIRouter, HTTPException, Query

from app.models import CategoryTotal, Expense, ExpenseCreate
from app.repositories import categories as categories_repo
from app.repositories import expenses as expenses_repo

router = APIRouter()


@router.get(
    "/",
    response_model=list[Expense],
    summary="List expenses",
    response_description="All stored expenses or those of one category",
)
def get_expenses(
    category_id: int | None = Query(
        None, description="Only return expenses of this category"
    ),
):
    """Return all expenses, optionally only those of one category."""
    return expenses_repo.list_expenses(category_id)


@router.get(
    "/summary",
    response_model=list[CategoryTotal],
    summary="Sum expenses per category",
    response_description="The total amount per category, highest first",
)
def get_summary():
    """Return how much was spent in each category."""
    return expenses_repo.sum_by_category()


@router.get(
    "/{expense_id}",
    response_model=Expense,
    summary="Get a single expense",
    response_description="The requested expense",
    responses={404: {"description": "Expense not found"}},
)
def get_expense(expense_id: int):
    """Return one expense by its id."""
    expense = expenses_repo.find_expense_by_id(expense_id)
    if expense is None:
        raise HTTPException(status_code=404, detail=f"Expense {expense_id} not found")
    return expense


@router.post(
    "/",
    response_model=Expense,
    status_code=201,
    summary="Create an expense",
    response_description="The newly created expense",
    responses={400: {"description": "The given category does not exist"}},
)
def create_expense(expense: ExpenseCreate):
    """Create a new expense and return it."""
    if (
        expense.category_id is not None
        and categories_repo.find_category_by_id(expense.category_id) is None
    ):
        raise HTTPException(
            status_code=400, detail=f"Category {expense.category_id} does not exist"
        )
    return expenses_repo.add_expense(expense)


@router.put(
    "/{expense_id}",
    response_model=Expense,
    summary="Replace an expense",
    response_description="The updated expense",
    responses={
        400: {"description": "The given category does not exist"},
        404: {"description": "Expense not found"},
    },
)
def replace_expense(expense_id: int, expense: ExpenseCreate):
    """Replace all fields of an existing expense."""
    if (
        expense.category_id is not None
        and categories_repo.find_category_by_id(expense.category_id) is None
    ):
        raise HTTPException(
            status_code=400, detail=f"Category {expense.category_id} does not exist"
        )
    replaced_expense = expenses_repo.replace_expense(expense_id, expense)
    if replaced_expense is None:
        raise HTTPException(status_code=404, detail=f"Expense {expense_id} not found")
    return replaced_expense


@router.delete(
    "/{expense_id}",
    status_code=204,
    summary="Delete an expense",
    responses={404: {"description": "Expense not found"}},
)
def delete_expense(expense_id: int):
    """Delete an expense by its id."""
    if expenses_repo.delete_expense(expense_id) is None:
        raise HTTPException(status_code=404, detail=f"Expense {expense_id} not found")
