import os

import psycopg


def connect() -> psycopg.Connection:
    """Open a new connection to the database given in DATABASE_URL."""
    return psycopg.connect(os.environ["DATABASE_URL"])
