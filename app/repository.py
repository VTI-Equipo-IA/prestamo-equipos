"""Acceso a datos con sqlite3. Todas las consultas usan parámetros, nunca texto concatenado."""

import sqlite3
from datetime import date


def get_equipment(conn: sqlite3.Connection, equipment_id: int) -> sqlite3.Row | None:
    return conn.execute("SELECT * FROM equipment WHERE id = ?", (equipment_id,)).fetchone()


def list_equipment(conn: sqlite3.Connection, category: str | None = None) -> list[dict]:
    query = "SELECT * FROM equipment"
    params: tuple = ()
    if category is not None:
        query += " WHERE category = ?"
        params = (category,)
    rows = conn.execute(query + " ORDER BY code", params).fetchall()
    return [dict(row) for row in rows]


def search_equipment(conn: sqlite3.Connection, term: str) -> list[dict]:
    pattern = f"%{term}%"
    rows = conn.execute(
        "SELECT * FROM equipment WHERE name LIKE ? OR code LIKE ? ORDER BY code",
        (pattern, pattern),
    ).fetchall()
    return [dict(row) for row in rows]


def get_borrower(conn: sqlite3.Connection, borrower_id: int) -> sqlite3.Row | None:
    return conn.execute("SELECT * FROM borrowers WHERE id = ?", (borrower_id,)).fetchone()


def get_loan(conn: sqlite3.Connection, loan_id: int) -> sqlite3.Row | None:
    return conn.execute("SELECT * FROM loans WHERE id = ?", (loan_id,)).fetchone()


def get_loans_by_ids(conn: sqlite3.Connection, loan_ids: list[int]) -> list[dict]:
    if not loan_ids:
        return []
    placeholders = ", ".join("?" for _ in loan_ids)
    rows = conn.execute(
        f"SELECT * FROM loans WHERE id IN ({placeholders}) ORDER BY id", loan_ids
    ).fetchall()
    return [dict(row) for row in rows]


def count_active_loans(conn: sqlite3.Connection, borrower_id: int) -> int:
    row = conn.execute(
        "SELECT COUNT(*) FROM loans WHERE borrower_id = ? AND returned_on IS NULL",
        (borrower_id,),
    ).fetchone()
    return row[0]


def list_overdue_loans(conn: sqlite3.Connection, today: date) -> list[dict]:
    rows = conn.execute(
        "SELECT * FROM loans WHERE returned_on IS NULL AND due_date < ? ORDER BY due_date",
        (today.isoformat(),),
    ).fetchall()
    return [dict(row) for row in rows]


def list_loans_due_between(conn: sqlite3.Connection, start: date, end: date) -> list[dict]:
    rows = conn.execute(
        "SELECT * FROM loans WHERE returned_on IS NULL AND due_date >= ? AND due_date < ? "
        "ORDER BY due_date",
        (start.isoformat(), end.isoformat()),
    ).fetchall()
    return [dict(row) for row in rows]


def list_loans(conn: sqlite3.Connection) -> list[dict]:
    return [dict(row) for row in conn.execute("SELECT * FROM loans ORDER BY id").fetchall()]


def insert_loan(
    conn: sqlite3.Connection, equipment_id: int, borrower_id: int, loaned_on: date, due: date
) -> int:
    cursor = conn.execute(
        "INSERT INTO loans (equipment_id, borrower_id, loaned_on, due_date) VALUES (?, ?, ?, ?)",
        (equipment_id, borrower_id, loaned_on.isoformat(), due.isoformat()),
    )
    conn.execute("UPDATE equipment SET available = 0 WHERE id = ?", (equipment_id,))
    return cursor.lastrowid


def close_loan(
    conn: sqlite3.Connection, loan_id: int, equipment_id: int, returned_on: date, fee: int
) -> None:
    conn.execute(
        "UPDATE loans SET returned_on = ?, fee = ? WHERE id = ?",
        (returned_on.isoformat(), fee, loan_id),
    )
    conn.execute("UPDATE equipment SET available = 1 WHERE id = ?", (equipment_id,))


def set_due_date(conn: sqlite3.Connection, loan_id: int, due: date) -> None:
    conn.execute(
        "UPDATE loans SET due_date = ?, extended = 1 WHERE id = ?", (due.isoformat(), loan_id)
    )
