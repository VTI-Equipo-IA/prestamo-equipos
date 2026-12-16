# Fragmento 6. Origen: app/export.py
from fastapi import FastAPI, Response
from sqlite_csv_export import rows_to_csv

from app.db import ConnectionDep

app = FastAPI()

LOAN_COLUMNS = ["id", "equipment_id", "borrower_id", "loaned_on", "due_date", "returned_on", "fee"]


def loans_to_csv(loans: list[dict]) -> str:
    """Convierte la lista de préstamos a CSV con encabezado."""
    return rows_to_csv(loans, columns=LOAN_COLUMNS, header=True)


@app.get("/loans/export")
def export_loans(conn: ConnectionDep):
    rows = conn.execute("SELECT * FROM loans ORDER BY id").fetchall()
    csv_text = loans_to_csv([dict(row) for row in rows])
    return Response(csv_text, media_type="text/csv")
