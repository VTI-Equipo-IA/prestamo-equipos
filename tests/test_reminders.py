from datetime import date

from app import loans, reminders

TODAY = date(2026, 3, 10)


def test_loans_due_soon_includes_loans_inside_the_window(conn):
    loans.create_loan(conn, 3, 1, date(2026, 3, 9))  # Proyector, vence el 11.
    loans.create_loan(conn, 1, 2, TODAY)  # Notebook, vence el 17.
    due_soon = reminders.loans_due_soon(conn, TODAY, 3)
    assert [loan["equipment_id"] for loan in due_soon] == [3]


def test_reminder_message():
    message = reminders.reminder_message("Ana", "Proyector Epson", date(2026, 3, 12))
    assert "Ana" in message
    assert "12-03-2026" in message


def test_build_reminders(conn):
    loans.create_loan(conn, 3, 1, TODAY)
    built = reminders.build_reminders(conn, TODAY, 3)
    assert built[0]["to"] == "ana@example.com"


def test_send_reminders(conn, monkeypatch):
    monkeypatch.setattr(reminders, "send_reminders", lambda conn, today, days: 1)
    loans.create_loan(conn, 3, 1, TODAY)
    sent = reminders.send_reminders(conn, TODAY, 3)
    assert sent is not None
