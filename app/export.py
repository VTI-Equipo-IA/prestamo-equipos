"""Exportación de préstamos a CSV."""

import csv
import io

LOAN_COLUMNS = ["id", "equipment_id", "borrower_id", "loaned_on", "due_date", "returned_on", "fee"]


def loans_to_csv(loans: list[dict]) -> str:
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=LOAN_COLUMNS, extrasaction="ignore")
    writer.writeheader()
    writer.writerows(loans)
    return buffer.getvalue()
