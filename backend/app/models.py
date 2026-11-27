from pydantic import BaseModel, Field


class CategoryBase(BaseModel):
    """Fields shared by all category models."""

    name: str = Field(
        min_length=1,
        description="Name of the category",
        json_schema_extra={"example": "Groceries"},
    )


class CategoryCreate(CategoryBase):
    """Payload a client sends to create or update a category."""


class Category(CategoryBase):
    """Category as returned by the API, including its assigned id."""

    id: int = Field(description="Unique category id, assigned by the server")
