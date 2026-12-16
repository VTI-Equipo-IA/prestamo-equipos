from datetime import date

from pydantic import BaseModel, Field


class LoanCreate(BaseModel):
    equipment_id: int
    borrower_id: int


class LoanExtend(BaseModel):
    extra_days: int = Field(ge=1, le=7)


class Loan(BaseModel):
    id: int
    equipment_id: int
    borrower_id: int
    loaned_on: date
    due_date: date
    returned_on: date | None
    extended: bool
    fee: int


class Equipment(BaseModel):
    id: int
    code: str
    name: str
    category: str
    available: bool
