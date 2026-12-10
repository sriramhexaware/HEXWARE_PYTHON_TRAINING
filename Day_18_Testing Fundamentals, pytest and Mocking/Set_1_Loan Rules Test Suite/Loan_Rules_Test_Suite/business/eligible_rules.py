
def check_age(age):
    if not isinstance(age, int) or isinstance(age, bool):
        raise TypeError("Age must be an integer")

    if age < 21:
        return "Rejected - Age below 21"
    elif age > 60:
        return "Rejected - Age above 60"

    return "Eligible"


def check_income(income, emi):
    if income <= 0:
        return "Invalid - Income must be positive"

    if emi < 0:
        return "Invalid - EMI cannot be negative"

    if emi / income > 0.40:
        return "Rejected - High EMI ratio"

    return "Eligible"


def check_credit_score(score):
    if not isinstance(score, int) or isinstance(score, bool):
        raise TypeError("Credit score must be an integer")

    if score < 300 or score > 900:
        return "Invalid - Credit score out of range"

    if score < 650:
        return "Rejected - Credit score below minimum"

    return "Valid"


def check_employment(employment_type):
    if employment_type == "Salaried":
        return "Preferred"

    if employment_type == "Self-employed":
        return "Additional Verification"

    return "Invalid - Employment type"


def check_existing_loans(existing_loans):
    if existing_loans < 0:
        return "Invalid - Existing loans cannot be negative"

    if existing_loans > 2:
        return "Rejected - Too many existing loans"

    return "Eligible"


def check_eligibility(applicant):
    results = [
        check_age(applicant["age"]),
        check_income(applicant["income"], applicant["emi"]),
        check_credit_score(applicant["credit_score"]),
        check_employment(applicant["employment_type"]),
        check_existing_loans(applicant["existing_loans"])
    ]

    if any(result.startswith(("Rejected", "Invalid")) for result in results):
        return "Loan Rejected"

    return "Loan Approved"
