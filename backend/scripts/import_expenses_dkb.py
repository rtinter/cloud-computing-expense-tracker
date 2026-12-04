"""Import booked expenses from a DKB bank export (CSV) through the API.

Usage: python backend/scripts/import_expenses_dkb.py data/sample_bank_export.csv
"""

import sys
from datetime import datetime
from decimal import Decimal
from pathlib import Path

import httpx
import pandas as pd

API_URL = "http://localhost:8000"

COLUMN_DATE = "Buchungsdatum"
COLUMN_STATUS = "Status"
COLUMN_PAYEE = "Zahlungsempf\u00e4nger*in"
COLUMN_PURPOSE = "Verwendungszweck"
COLUMN_TYPE = "Umsatztyp"
COLUMN_AMOUNT = "Betrag (\u20ac)"

CATEGORY_MAP = {
    "rewe": "Groceries",
    "aldi": "Groceries",
    "mensa": "Groceries",
    "aral": "Car",
    "netflix": "Streaming",
    "spotify": "Streaming",
    "insurance": "Insurance",
    "krankenkasse": "Insurance",
    "property": "Rent",
    "miete": "Rent",
}


def find_header_line(path: Path) -> int:
    """Return the number of lines above the table header."""
    with open(path, encoding="utf-8-sig") as file:
        for index, line in enumerate(file):
            if COLUMN_DATE in line:
                return index
    return 0


def read_booked_expenses(path: Path) -> pd.DataFrame:
    """Return only the booked outgoing payments of the export."""
    df = pd.read_csv(
        path, sep=";", skiprows=find_header_line(path), dtype=str, keep_default_na=False
    )
    is_booked = df[COLUMN_STATUS] == "Gebucht"
    is_expense = df[COLUMN_TYPE] == "Ausgang"
    return df[is_booked & is_expense]


def parse_amount(text: str) -> str:
    """Turn German amount like "-1.250,00" into "1250.00"."""
    return str(abs(Decimal(text.replace(".", "").replace(",", "."))))


def parse_date(text: str) -> str:
    """Turn a German date like "28.11.26" into "2026-11-28"."""
    return datetime.strptime(text, "%d.%m.%y").date().isoformat()


def find_category_name(text: str) -> str | None:
    """Return the category of the first keyword found in the text, or None."""
    for keyword, category_name in CATEGORY_MAP.items():
        if keyword in text.lower():
            return category_name
    return None


def main() -> None:
    """Send every booked outgoing payment of the file to POST /expenses/."""
    expenses = read_booked_expenses(Path(sys.argv[1]))
    categories = httpx.get(f"{API_URL}/categories/").json()
    category_ids = {category["name"]: category["id"] for category in categories}
    for index, row in enumerate(expenses.to_dict("records")):
        category_name = find_category_name(row[COLUMN_PAYEE])
        if category_name is None:
            category_name = find_category_name(row[COLUMN_PURPOSE])
        expense = {
            "amount": parse_amount(row[COLUMN_AMOUNT]),
            "spent_on": parse_date(row[COLUMN_DATE]),
            "payee": row[COLUMN_PAYEE],
            "description": row[COLUMN_PURPOSE],
            "category_id": category_ids.get(category_name),
        }
        httpx.post(f"{API_URL}/expenses/", json=expense).raise_for_status()
        print(f"{index}: {expense} imported.")
    print(f"Overall: Imported {len(expenses)} expenses.")


if __name__ == "__main__":
    main()
