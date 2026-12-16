# Fragmento 4. Origen: app/repository.py
import sqlite3


def get_loans_by_ids(conn: sqlite3.Connection, loan_ids: list[int]) -> list[dict]:
    """Devuelve los préstamos cuyos identificadores están en la lista."""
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
