import sqlite3
from collections.abc import Iterator

import pytest
from fastapi.testclient import TestClient

from app.db import connect, get_connection
from app.main import app


@pytest.fixture
def conn() -> Iterator[sqlite3.Connection]:
    connection = connect(":memory:")
    connection.executemany(
        "INSERT INTO equipment (code, name, category) VALUES (?, ?, ?)",
        [
            ("NB-001", "Notebook Lenovo", "notebook"),
            ("NB-002", "Notebook Dell", "notebook"),
            ("PR-001", "Proyector Epson", "proyector"),
            ("CA-001", "Cámara Canon", "camara"),
        ],
    )
    connection.executemany(
        "INSERT INTO borrowers (name, email) VALUES (?, ?)",
        [("Ana", "ana@example.com"), ("Luis", "luis@example.com")],
    )
    connection.commit()
    yield connection
    connection.close()


@pytest.fixture
def client(conn: sqlite3.Connection) -> Iterator[TestClient]:
    app.dependency_overrides[get_connection] = lambda: conn
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()
