from datetime import date, timedelta

import pytest

from app import loans

TODAY = date(2026, 3, 10)
NOTEBOOK, NOTEBOOK_2, PROJECTOR, CAMERA = 1, 2, 3, 4
ANA, LUIS = 1, 2


def test_loan_due_date_depends_on_category(conn):
    notebook_loan = loans.create_loan(conn, NOTEBOOK, ANA, TODAY)
    projector_loan = loans.create_loan(conn, PROJECTOR, ANA, TODAY)
    assert notebook_loan["due_date"] == "2026-03-17"
    assert projector_loan["due_date"] == "2026-03-12"


def test_loaned_equipment_is_not_available(conn):
    loans.create_loan(conn, NOTEBOOK, ANA, TODAY)
    with pytest.raises(loans.LoanError, match="no está disponible"):
        loans.create_loan(conn, NOTEBOOK, LUIS, TODAY)


def test_borrower_cannot_exceed_active_loan_limit(conn):
    for equipment_id in (NOTEBOOK, NOTEBOOK_2, PROJECTOR):
        loans.create_loan(conn, equipment_id, ANA, TODAY)
    with pytest.raises(loans.LoanError, match="más de 3"):
        loans.create_loan(conn, CAMERA, ANA, TODAY)


def test_returned_loans_do_not_count_for_the_limit(conn):
    first = loans.create_loan(conn, NOTEBOOK, ANA, TODAY)
    loans.create_loan(conn, NOTEBOOK_2, ANA, TODAY)
    loans.create_loan(conn, PROJECTOR, ANA, TODAY)
    loans.return_loan(conn, first["id"], TODAY)
    assert loans.create_loan(conn, CAMERA, ANA, TODAY)["borrower_id"] == ANA


def test_unknown_equipment_or_borrower(conn):
    with pytest.raises(loans.NotFoundError):
        loans.create_loan(conn, 99, ANA, TODAY)
    with pytest.raises(loans.NotFoundError):
        loans.create_loan(conn, NOTEBOOK, 99, TODAY)


def test_return_on_time_has_no_fee_and_frees_equipment(conn):
    loan = loans.create_loan(conn, NOTEBOOK, ANA, TODAY)
    returned = loans.return_loan(conn, loan["id"], TODAY + timedelta(days=7))
    assert returned["fee"] == 0
    assert returned["returned_on"] == "2026-03-17"
    assert loans.create_loan(conn, NOTEBOOK, LUIS, TODAY)["equipment_id"] == NOTEBOOK


def test_late_return_is_charged(conn):
    loan = loans.create_loan(conn, NOTEBOOK, ANA, TODAY)  # Vence el 17.
    returned = loans.return_loan(conn, loan["id"], date(2026, 3, 20))  # 3 días tarde.
    assert returned["fee"] == 2000  # 3 días menos 1 de gracia, a 1000 por día.


def test_loan_cannot_be_returned_twice(conn):
    loan = loans.create_loan(conn, NOTEBOOK, ANA, TODAY)
    loans.return_loan(conn, loan["id"], TODAY)
    with pytest.raises(loans.LoanError, match="ya fue devuelto"):
        loans.return_loan(conn, loan["id"], TODAY)


def test_return_unknown_loan(conn):
    with pytest.raises(loans.NotFoundError):
        loans.return_loan(conn, 99, TODAY)


def test_extend_loan_once(conn):
    loan = loans.create_loan(conn, PROJECTOR, ANA, TODAY)
    extended = loans.extend_loan(conn, loan["id"], 3, TODAY)
    assert extended["due_date"] == "2026-03-15"
    with pytest.raises(loans.LoanError, match="una vez"):
        loans.extend_loan(conn, loan["id"], 1, TODAY)


@pytest.mark.parametrize("extra_days", [0, -1, 8])
def test_extension_days_must_be_in_range(conn, extra_days):
    loan = loans.create_loan(conn, PROJECTOR, ANA, TODAY)
    with pytest.raises(loans.LoanError, match="de 1 a 7"):
        loans.extend_loan(conn, loan["id"], extra_days, TODAY)


def test_overdue_loan_cannot_be_extended(conn):
    loan = loans.create_loan(conn, PROJECTOR, ANA, TODAY)  # Vence el 12.
    with pytest.raises(loans.LoanError, match="atrasado"):
        loans.extend_loan(conn, loan["id"], 2, date(2026, 3, 13))


def test_returned_or_unknown_loan_cannot_be_extended(conn):
    loan = loans.create_loan(conn, PROJECTOR, ANA, TODAY)
    loans.return_loan(conn, loan["id"], TODAY)
    with pytest.raises(loans.LoanError):
        loans.extend_loan(conn, loan["id"], 2, TODAY)
    with pytest.raises(loans.NotFoundError):
        loans.extend_loan(conn, 99, 2, TODAY)
