import sqlite3
from collections.abc import Iterator
from typing import Annotated

from fastapi import Depends

from app.config import settings

SCHEMA = """
CREATE TABLE IF NOT EXISTS equipment (
    id INTEGER PRIMARY KEY,
    code TEXT NOT NULL UNIQUE,
    name TEXT NOT NULL,
    category TEXT NOT NULL,
    available INTEGER NOT NULL DEFAULT 1
);
CREATE TABLE IF NOT EXISTS borrowers (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE
);
CREATE TABLE IF NOT EXISTS loans (
    id INTEGER PRIMARY KEY,
    equipment_id INTEGER NOT NULL REFERENCES equipment(id),
    borrower_id INTEGER NOT NULL REFERENCES borrowers(id),
    loaned_on TEXT NOT NULL,
    due_date TEXT NOT NULL,
    returned_on TEXT,
    extended INTEGER NOT NULL DEFAULT 0,
    fee INTEGER NOT NULL DEFAULT 0
);
"""


def connect(path: str | None = None) -> sqlite3.Connection:
    connection = sqlite3.connect(path or settings.database_path, check_same_thread=False)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    connection.executescript(SCHEMA)
    return connection


def get_connection() -> Iterator[sqlite3.Connection]:
    connection = connect()
    try:
        yield connection
    finally:
        connection.close()


ConnectionDep = Annotated[sqlite3.Connection, Depends(get_connection)]
