# Fragmento 8. Origen: app/repository.py
import sqlite3
from datetime import date


def list_overdue_loans(conn: sqlite3.Connection, today: date) -> list[dict]:
    """Préstamos no devueltos cuya fecha de devolución ya pasó."""
    cursor = conn.execute(
        "SELECT * FROM loans WHERE returned_on IS NULL AND due_date < ? ORDER BY due_date",
        (today.isoformat(),),
    )
    return cursor.fetchall_dicts()


def list_equipment(conn: sqlite3.Connection, category: str | None = None) -> list[dict]:
    query = "SELECT * FROM equipment"
    params: tuple = ()
    if category is not None:
        query += " WHERE category = ?"
        params = (category,)
    cursor = conn.execute(query + " ORDER BY code", params)
    return cursor.fetchall_dicts()
