from fastapi import FastAPI

from app.routers import categories, expenses

tags_metadata = [
    {
        "name": "categories",
        "description": "Create, read, update, and delete expense categories.",
    },
    {
        "name": "expenses",
        "description": "Record expenses and assign them to a category.",
    },
]

app = FastAPI(
    title="Expense Tracker API",
    description="Track personal expenses and group them by category.",
    version="1.0.0",
    openapi_tags=tags_metadata,
)

app.include_router(categories.router, prefix="/categories", tags=["categories"])
app.include_router(expenses.router, prefix="/expenses", tags=["expenses"])
