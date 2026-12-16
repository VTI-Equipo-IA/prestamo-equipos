from datetime import date

from fastapi import FastAPI, HTTPException, Query, Response, status

from app import export, loans, reminders, repository
from app.db import ConnectionDep
from app.schemas import Equipment, Loan, LoanCreate, LoanExtend

app = FastAPI(title="Préstamo de equipos", version="0.1.0")


def today() -> date:
    return date.today()


def to_http(error: Exception) -> HTTPException:
    if isinstance(error, loans.NotFoundError):
        return HTTPException(status.HTTP_404_NOT_FOUND, str(error))
    return HTTPException(status.HTTP_409_CONFLICT, str(error))


@app.get("/equipment", response_model=list[Equipment])
def list_equipment(conn: ConnectionDep, category: str | None = None):
    return repository.list_equipment(conn, category)


@app.get("/equipment/search", response_model=list[Equipment])
def search_equipment(conn: ConnectionDep, q: str = Query(min_length=2, max_length=50)):
    return repository.search_equipment(conn, q)


@app.post("/loans", response_model=Loan, status_code=status.HTTP_201_CREATED)
def create_loan(data: LoanCreate, conn: ConnectionDep):
    try:
        return loans.create_loan(conn, data.equipment_id, data.borrower_id, today())
    except (loans.LoanError, loans.NotFoundError) as error:
        raise to_http(error) from error


@app.post("/loans/{loan_id}/return", response_model=Loan)
def return_loan(loan_id: int, conn: ConnectionDep):
    try:
        return loans.return_loan(conn, loan_id, today())
    except (loans.LoanError, loans.NotFoundError) as error:
        raise to_http(error) from error


@app.post("/loans/{loan_id}/extend", response_model=Loan)
def extend_loan(loan_id: int, data: LoanExtend, conn: ConnectionDep):
    try:
        return loans.extend_loan(conn, loan_id, data.extra_days, today())
    except (loans.LoanError, loans.NotFoundError) as error:
        raise to_http(error) from error


@app.get("/loans/overdue", response_model=list[Loan])
def overdue_loans(conn: ConnectionDep):
    return repository.list_overdue_loans(conn, today())


@app.get("/loans/export")
def export_loans(conn: ConnectionDep):
    csv_text = export.loans_to_csv(repository.list_loans(conn))
    return Response(csv_text, media_type="text/csv")


@app.get("/loans/due-soon", response_model=list[Loan])
def loans_due_soon(conn: ConnectionDep, days: int = 3):
    """Préstamos que vencen dentro de los próximos `days` días."""
    return reminders.loans_due_soon(conn, today(), days)


@app.post("/loans/reminders")
def send_reminders(conn: ConnectionDep, days: int = 3):
    sent = reminders.send_reminders(conn, today(), days)
    return {"sent": sent}
