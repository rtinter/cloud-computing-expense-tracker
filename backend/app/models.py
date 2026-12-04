from datetime import date
from decimal import Decimal

from pydantic import BaseModel, Field


class CategoryBase(BaseModel):
    """Fields shared by all category models."""

    name: str = Field(
        min_length=1,
        description="Name of the category",
        json_schema_extra={"example": "Groceries"},
    )


class CategoryCreate(CategoryBase):
    """Payload a client sends to create or replace a category."""


class Category(CategoryBase):
    """Category as returned by the API, including its assigned id."""

    id: int = Field(description="Unique category id, assigned by the server")


class ExpenseBase(BaseModel):
    """Fields shared by all expense models."""

    amount: Decimal = Field(
        gt=0,
        description="Amount in EUR",
        json_schema_extra={"example": "23.50"},
    )
    spent_on: date = Field(
        description="Date of the expense",
        json_schema_extra={"example": "2026-11-27"},
    )
    payee: str = Field(
        min_length=1,
        description="Who received the money",
        json_schema_extra={"example": "REWE"},
    )
    description: str = Field(
        default="",
        description="Purpose of the payment",
        json_schema_extra={"example": "Weekly groceries"},
    )
    category_id: int | None = Field(
        default=None,
        description="Id of an existing category, or null if uncategorized",
        json_schema_extra={"example": 1},
    )


class ExpenseCreate(ExpenseBase):
    """Payload a client sends to create or replace an expense."""


class Expense(ExpenseBase):
    """Expense as returned by the API, including its assigned id."""

    id: int = Field(description="Unique expense id, assigned by the server")


class CategoryTotal(BaseModel):
    """Sum of all expenses in one category."""

    category: str | None = Field(
        description="Category name, or null for uncategorized expenses"
    )
    total: Decimal = Field(description="Sum of the expenses in EUR")
