"""Cálculo de multas por devolución atrasada."""

from datetime import date

DAILY_FEE = 1000  # Pesos por día de atraso.
GRACE_DAYS = 1  # Días de atraso que no se cobran.
MAX_FEE = 15000  # Tope de la multa por préstamo.
CATEGORY_MULTIPLIER = {"camara": 2}  # Las cámaras tienen más demanda y se cobran al doble.


def days_late(due_date: date, returned_on: date) -> int:
    """Días de atraso. Devolver antes o el mismo día del vencimiento no es atraso."""
    return max(0, (returned_on - due_date).days)


def late_fee(due_date: date, returned_on: date, category: str) -> int:
    chargeable_days = max(0, days_late(due_date, returned_on) - GRACE_DAYS)
    multiplier = CATEGORY_MULTIPLIER.get(category, 1)
    return min(chargeable_days * DAILY_FEE * multiplier, MAX_FEE)
