import sys

import httpx
import pandas as pd

API_URL = "http://localhost:8000"

EXPENSE_FIELDS = ["id", "spent_on", "payee", "description", "amount", "category_id"]
EXPORT_COLUMNS = ["id", "spent_on", "payee", "description", "amount", "category"]


def main() -> None:
    """Write every expense into the given file, with the category name."""
    expenses = httpx.get(f"{API_URL}/expenses/").json()
    categories = httpx.get(f"{API_URL}/categories/").json()
    category_names = {category["id"]: category["name"] for category in categories}

    df = pd.DataFrame(expenses, columns=EXPENSE_FIELDS, dtype=object)
    df["category"] = df["category_id"].map(category_names)
    df[EXPORT_COLUMNS].to_csv(sys.argv[1], index=False)
    print(f"Exported {len(df)} expenses to {sys.argv[1]}.")


if __name__ == "__main__":
    main()
