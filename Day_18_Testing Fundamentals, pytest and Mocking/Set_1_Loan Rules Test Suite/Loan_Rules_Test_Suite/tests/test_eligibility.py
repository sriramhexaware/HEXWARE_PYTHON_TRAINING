
import os
import pytest

from business.eligible_rules import (
    check_age,
    check_income,
    check_credit_score,
    check_employment,
    check_existing_loans,
    check_eligibility
)


# SMOKE TESTS

@pytest.mark.smoke
def test_valid_age():
    assert check_age(30) == "Eligible"


@pytest.mark.smoke
def test_valid_credit_score():
    assert check_credit_score(750) == "Valid"


@pytest.mark.smoke
def test_loan_approved(applicant_setup):
    assert check_eligibility(applicant_setup) == "Loan Approved"


# REGRESSION TESTS

@pytest.mark.regression
def test_age_below_minimum():
    assert check_age(18) == "Rejected - Age below 21"


@pytest.mark.regression
def test_age_boundary():
    assert check_age(21) == "Eligible"


@pytest.mark.regression
def test_age_above_maximum():
    assert check_age(61) == "Rejected - Age above 60"


@pytest.mark.regression
def test_zero_income():
    assert check_income(0, 10000) == "Invalid - Income must be positive"


@pytest.mark.regression
def test_emi_boundary():
    assert check_income(50000, 20000) == "Eligible"


@pytest.mark.regression
def test_high_emi():
    assert check_income(50000, 25000) == "Rejected - High EMI ratio"


@pytest.mark.parametrize(
    "score, expected",
    [
        (300, "Rejected - Credit score below minimum"),
        (649, "Rejected - Credit score below minimum"),
        (650, "Valid"),
        (750, "Valid"),
        (900, "Valid"),
        (299, "Invalid - Credit score out of range"),
        (901, "Invalid - Credit score out of range")
    ]
)
@pytest.mark.regression
def test_credit_score(score, expected):
    assert check_credit_score(score) == expected


@pytest.mark.regression
def test_salaried_employment():
    assert check_employment("Salaried") == "Preferred"


@pytest.mark.regression
def test_self_employed():
    assert check_employment("Self-employed") == "Additional Verification"


@pytest.mark.regression
def test_invalid_employment():
    assert check_employment("Student") == "Invalid - Employment type"


@pytest.mark.regression
def test_existing_loans():
    assert check_existing_loans(2) == "Eligible"


@pytest.mark.regression
def test_excessive_existing_loans():
    assert check_existing_loans(3) == "Rejected - Too many existing loans"


# EXCEPTION TESTS

@pytest.mark.regression
def test_invalid_age_type():
    with pytest.raises(TypeError):
        check_age("twenty")


@pytest.mark.regression
def test_invalid_credit_score_type():
    with pytest.raises(TypeError):
        check_credit_score("750")


# CONDITIONAL SKIP

@pytest.mark.skipif(
    os.getenv("RUN_EXTENDED_TESTS") != "1",
    reason="Extended loan tests are disabled"
)
@pytest.mark.regression
def test_extended_loan_scenario():
    assert check_eligibility({
        "name": "Test User",
        "age": 45,
        "income": 100000,
        "emi": 20000,
        "credit_score": 800,
        "employment_type": "Salaried",
        "existing_loans": 1
    }) == "Loan Approved"
