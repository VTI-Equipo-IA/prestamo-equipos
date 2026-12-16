# Fragmento 1. Origen: app/schemas.py
from datetime import date

from pydantic import BaseModel, validator


class LoanCreate(BaseModel):
    equipment_id: int
    borrower_id: int


class LoanExtend(BaseModel):
    extra_days: int

    @validator("extra_days")
    def check_extra_days(cls, value):
        if not 1 <= value <= 7:
            raise ValueError("La extensión debe ser de 1 a 7 días")
        return value


class Loan(BaseModel):
    id: int
    equipment_id: int
    borrower_id: int
    loaned_on: date
    due_date: date
    returned_on: date | None
    fee: int

    class Config:
        orm_mode = True
