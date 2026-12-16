from datetime import date

import pytest

from app import main


@pytest.fixture(autouse=True)
def fixed_today(monkeypatch):
    monkeypatch.setattr(main, "today", lambda: date(2026, 3, 10))


def test_list_equipment_by_category(client):
    codes = [item["code"] for item in client.get("/equipment?category=notebook").json()]
    assert codes == ["NB-001", "NB-002"]


def test_search_equipment(client):
    names = [item["name"] for item in client.get("/equipment/search?q=epson").json()]
    assert names == ["Proyector Epson"]


def test_search_treats_input_as_text(client):
    response = client.get("/equipment/search", params={"q": "' OR '1'='1"})
    assert response.status_code == 200
    assert response.json() == []


def test_search_requires_two_characters(client):
    assert client.get("/equipment/search?q=a").status_code == 422


def test_loan_lifecycle(client):
    created = client.post("/loans", json={"equipment_id": 1, "borrower_id": 1})
    assert created.status_code == 201
    loan_id = created.json()["id"]

    assert client.post("/loans", json={"equipment_id": 1, "borrower_id": 2}).status_code == 409
    extended = client.post(f"/loans/{loan_id}/extend", json={"extra_days": 2})
    assert extended.json()["due_date"] == "2026-03-19"
    returned = client.post(f"/loans/{loan_id}/return")
    assert returned.json()["fee"] == 0


def test_extend_validates_days(client):
    loan_id = client.post("/loans", json={"equipment_id": 1, "borrower_id": 1}).json()["id"]
    response = client.post(f"/loans/{loan_id}/extend", json={"extra_days": 30})
    assert response.status_code == 422


def test_unknown_loan_returns_404(client):
    assert client.post("/loans/99/return").status_code == 404


def test_overdue_loans(client, monkeypatch):
    client.post("/loans", json={"equipment_id": 3, "borrower_id": 1})  # Vence el 12.
    assert client.get("/loans/overdue").json() == []
    monkeypatch.setattr(main, "today", lambda: date(2026, 3, 13))
    assert [loan["equipment_id"] for loan in client.get("/loans/overdue").json()] == [3]


def test_export_loans_as_csv(client):
    client.post("/loans", json={"equipment_id": 1, "borrower_id": 1})
    response = client.get("/loans/export")
    assert response.headers["content-type"].startswith("text/csv")
    lines = response.text.strip().splitlines()
    assert lines[0] == "id,equipment_id,borrower_id,loaned_on,due_date,returned_on,fee"
    assert lines[1].startswith("1,1,1,2026-03-10,2026-03-17")
