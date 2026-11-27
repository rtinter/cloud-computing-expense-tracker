from fastapi import FastAPI

from app.routers import categories

tags_metadata = [
    {
        "name": "categories",
        "description": "Create, read, update, and delete expense categories.",
    },
]

app = FastAPI(
    title="Expense Tracker API",
    description="Track personal expenses and group them by category.",
    version="0.1.0",
    openapi_tags=tags_metadata,
)

app.include_router(categories.router, prefix="/categories", tags=["categories"])
