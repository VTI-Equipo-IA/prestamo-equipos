"""Reglas de negocio de los préstamos."""

import sqlite3
from datetime import date, timedelta

from app import fees, repository

MAX_ACTIVE_LOANS = 3
LOAN_DAYS = {"notebook": 7, "proyector": 2, "camara": 3}
MAX_EXTENSION_DAYS = 7


class LoanError(Exception):
    """Una regla de negocio impide la operación."""


class NotFoundError(Exception):
    pass


def due_date_for(category: str, loaned_on: date) -> date:
    return loaned_on + timedelta(days=LOAN_DAYS[category])


def create_loan(conn: sqlite3.Connection, equipment_id: int, borrower_id: int, today: date) -> dict:
    equipment = repository.get_equipment(conn, equipment_id)
    if equipment is None:
        raise NotFoundError("Equipo no encontrado")
    if repository.get_borrower(conn, borrower_id) is None:
        raise NotFoundError("Solicitante no encontrado")
    if not equipment["available"]:
        raise LoanError("El equipo no está disponible")
    if repository.count_active_loans(conn, borrower_id) >= MAX_ACTIVE_LOANS:
        raise LoanError(f"No se pueden tener más de {MAX_ACTIVE_LOANS} préstamos activos")

    due = due_date_for(equipment["category"], today)
    loan_id = repository.insert_loan(conn, equipment_id, borrower_id, today, due)
    conn.commit()
    return dict(repository.get_loan(conn, loan_id))


def return_loan(conn: sqlite3.Connection, loan_id: int, today: date) -> dict:
    loan = repository.get_loan(conn, loan_id)
    if loan is None:
        raise NotFoundError("Préstamo no encontrado")
    if loan["returned_on"] is not None:
        raise LoanError("El préstamo ya fue devuelto")

    equipment = repository.get_equipment(conn, loan["equipment_id"])
    fee = fees.late_fee(date.fromisoformat(loan["due_date"]), today, equipment["category"])
    repository.close_loan(conn, loan_id, loan["equipment_id"], today, fee)
    conn.commit()
    return dict(repository.get_loan(conn, loan_id))


def extend_loan(conn: sqlite3.Connection, loan_id: int, extra_days: int, today: date) -> dict:
    if not 1 <= extra_days <= MAX_EXTENSION_DAYS:
        raise LoanError(f"La extensión debe ser de 1 a {MAX_EXTENSION_DAYS} días")
    loan = repository.get_loan(conn, loan_id)
    if loan is None:
        raise NotFoundError("Préstamo no encontrado")
    if loan["returned_on"] is not None:
        raise LoanError("El préstamo ya fue devuelto")
    if loan["extended"]:
        raise LoanError("El préstamo ya fue extendido una vez")
    due = date.fromisoformat(loan["due_date"])
    if due < today:
        raise LoanError("No se puede extender un préstamo atrasado")

    repository.set_due_date(conn, loan_id, due + timedelta(days=extra_days))
    conn.commit()
    return dict(repository.get_loan(conn, loan_id))
