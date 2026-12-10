
import pytest
from business.applicant import Applicant


# Function-scoped fixture
@pytest.fixture(scope="function")
def applicant_setup():
    applicant = Applicant(
        name="Sriram",
        age=30,
        income=50000,
        emi=15000,
        credit_score=750,
        employment_type="Salaried",
        existing_loans=1
    )
    return applicant


# Module-scoped fixture
@pytest.fixture(scope="module")
def shared_applicant():
    applicant = Applicant(
        name="Arun",
        age=35,
        income=60000,
        emi=20000,
        credit_score=800,
        employment_type="Self-employed",
        existing_loans=0
    )
    return applicant
