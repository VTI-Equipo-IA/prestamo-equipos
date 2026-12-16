"""Recordatorios de devolución para préstamos que están por vencer."""

import sqlite3
from datetime import date, timedelta

from app import repository
from app.config import settings


def loans_due_soon(conn: sqlite3.Connection, today: date, days: int) -> list[dict]:
    """Préstamos activos que vencen desde hoy hasta dentro de `days` días."""
    return repository.list_loans_due_between(conn, today, today + timedelta(days=days))


def reminder_message(borrower_name: str, equipment_name: str, due_date: date) -> str:
    return (
        f"Hola {borrower_name}. Te recordamos que el equipo '{equipment_name}' "
        f"debe devolverse a más tardar el {due_date:%d-%m-%Y}."
    )


def build_reminders(conn: sqlite3.Connection, today: date, days: int) -> list[dict]:
    result = []
    for loan in loans_due_soon(conn, today, days):
        borrower = repository.get_borrower(conn, loan["borrower_id"])
        equipment = repository.get_equipment(conn, loan["equipment_id"])
        result.append(
            {
                "to": borrower["email"],
                "body": reminder_message(
                    borrower["name"], equipment["name"], date.fromisoformat(loan["due_date"])
                ),
            }
        )
    return result


def send_reminders(conn: sqlite3.Connection, today: date, days: int) -> int:
    from due_reminders import ReminderClient

    client = ReminderClient(api_url=settings.mail_api_url, api_key=settings.mail_api_key)
    reminders = build_reminders(conn, today, days)
    for reminder in reminders:
        client.send(to=reminder["to"], subject="Recordatorio de devolución", body=reminder["body"])
    return len(reminders)
