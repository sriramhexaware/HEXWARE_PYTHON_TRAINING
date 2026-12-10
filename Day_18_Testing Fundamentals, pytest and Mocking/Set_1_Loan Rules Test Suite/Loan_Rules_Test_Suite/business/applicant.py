
from typing import TypedDict


class Applicant(TypedDict):
    name: str
    age: int
    income: float
    emi: float
    credit_score: int
    employment_type: str
    existing_loans: int
