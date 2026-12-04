# Expense Tracker API

A REST API to record personal expenses and group them by category.
Bank exports (currently only DKB CSV) can be imported and all expenses can be exported as a CSV.

Built with FastAPI and PostgreSQL, running in Docker Compose.

## Requirements

- Docker with Docker Compose
- Python 3.12+ (only for the import and export scripts)
- `make` (optional, every command is also listed as a plain `docker compose` command)

## Setup

```bash
cp .env.example .env
```

Set your own password in `.env`. The file contains the database credentials and is
not tracked by git.

## Run

```bash
make start            # docker compose up --build
```

- Swagger UI: http://localhost:8000/docs

Stop with `make stop` (`docker compose down`). The data is kept in a Docker volume.
`make reset-db` deletes it and starts again with the seed categories from `db/init.sql`.

## Endpoints

| Method | Path               | Description                                      |
|--------|--------------------|--------------------------------------------------|
| GET    | `/categories/`     | List all categories                              |
| GET    | `/categories/{id}` | Get one category                                 |
| POST   | `/categories/`     | Create a category                                |
| PUT    | `/categories/{id}` | Rename a category                                |
| DELETE | `/categories/{id}` | Delete a category, expenses with it change to category = null |
| GET    | `/expenses/`       | List expenses, optional `?category_id=`          |
| GET    | `/expenses/summary` | Total amount per category, highest first         |
| GET    | `/expenses/{id}`   | Get one expense                                  |
| POST   | `/expenses/`       | Create an expense                                |
| PUT    | `/expenses/{id}`   | Replace an expense                               |
| DELETE | `/expenses/{id}`   | Delete an expense                                |

### Status codes

| Code | Meaning                                                            |
|------|--------------------------------------------------------------------|
| 200  | Request succeeded                                                  |
| 201  | Resource created, the response contains it with its new id         |
| 204  | Resource deleted, no response body                                 |
| 400  | The expense refers to a category that does not exist               |
| 404  | No category or expense with this id                                |
| 409  | A category with this name already exists                           |
| 422  | Validation failed, e.g. empty name, amount not greater than 0, id is not a number |

## Tests and linting

```bash
make test             # docker compose run --rm --build tests
make lint             # docker compose run --rm --build --no-deps tests ruff check .
```

The tests run in their own container against a throwaway PostgreSQL container
(`db-test`), so the real data is never touched. `make test` removes that database
afterwards.

## Import and export

The scripts talk to the running API, so start it first with `make start`.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r backend/requirements-dev.txt

python backend/scripts/import_expenses_dkb.py data/sample_bank_export.csv
python backend/scripts/export_expenses.py data/expenses_export.csv
```

- The import reads a DKB export amd only keeps booked outgoing payments.
- It converts dates and amounts, assigns categories by keywords in the payee and then in the purpose column. 
- It sends each expense to `POST /expenses/`.
- The export writes all expenses, with their category name, into a CSV file.
- `data/sample_bank_export.csv` contains made-up data in the DKB format. Other CSV
  exports in `data/` are ignored by git.

## Project structure

```
backend/
  app/
    main.py            app setup and routers
    models.py          Pydantic models
    database.py        database connection
    routers/           HTTP endpoints
    repositories/      SQL queries
  tests/               pytest tests
  scripts/             import and export scripts
  Dockerfile           stages: base, test, production
db/init.sql            tables and seed categories
docker-compose.yml     db, api, and the test services
```
