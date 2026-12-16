# Fragmento 7. Origen: app/loans.py y app/main.py
import sqlite3
from datetime import date, timedelta

from pydantic import BaseModel

from app import repository


class LoanExtend(BaseModel):
    extra_days: int


def extend_loan(conn: sqlite3.Connection, loan_id: int, extra_days: int, today: date) -> dict:
    """Extiende un préstamo vigente. Cada préstamo se puede extender una sola vez."""
    loan = repository.get_loan(conn, loan_id)
    if loan is None:
        raise LookupError("Préstamo no encontrado")
    if loan["returned_on"] is not None:
        raise ValueError("El préstamo ya fue devuelto")
    if loan["extended"]:
        raise ValueError("El préstamo ya fue extendido una vez")
    due = date.fromisoformat(loan["due_date"])
    if due < today:
        raise ValueError("No se puede extender un préstamo atrasado")

    repository.set_due_date(conn, loan_id, due + timedelta(days=extra_days))
    conn.commit()
    return dict(repository.get_loan(conn, loan_id))
