# Fragmento 3. Origen: app/loans.py
from datetime import date, timedelta

LOAN_DAYS = {"notebook": 7, "proyector": 2, "camara": 3}
STAFF_LOAN_MONTHS = 1  # El personal puede pedir notebooks por un mes.


def due_date_for(category: str, loaned_on: date, is_staff: bool = False) -> date:
    """Calcula la fecha de devolución según la categoría y el tipo de solicitante."""
    if category not in LOAN_DAYS:
        raise ValueError(f"Categoría desconocida: {category}")
    if is_staff and category == "notebook":
        return loaned_on + timedelta(months=STAFF_LOAN_MONTHS)
    return loaned_on + timedelta(days=LOAN_DAYS[category])


def is_overdue(due_date: date, today: date) -> bool:
    return today > due_date
