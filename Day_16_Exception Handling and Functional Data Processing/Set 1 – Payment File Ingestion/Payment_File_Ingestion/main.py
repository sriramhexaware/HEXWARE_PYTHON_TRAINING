
import csv
from collections import Counter, defaultdict


class PaymentError(Exception):
    pass


class ValidationError(PaymentError):
    pass


class ReconciliationError(PaymentError):
    pass


class InvalidAmountError(ValidationError):
    pass


class AuditLogger:

    def __init__(self, filename):
        self.filename = filename

    def __enter__(self):
        self.file = open(self.filename, "w")
        return self.file

    def __exit__(self, exc_type, exc_value, traceback):
        self.file.close()
        print("Audit log closed")
        return False


def process_payment(row):
    try:
        amount = float(row["amount"])

        if amount <= 0:
            raise InvalidAmountError("Amount must be positive")

        if row["mode"] not in ["UPI", "CARD", "CASH", "NETBANKING"]:
            raise ValidationError("Invalid payment mode")

        return {
            "payment_id": row["payment_id"],
            "customer": row["customer"],
            "amount": amount,
            "mode": row["mode"]
        }

    except ValueError as e:
        raise InvalidAmountError("Invalid amount format") from e


def read_payments():
    valid_payments = []
    failures = []

    with open("payments.csv", "r", newline="") as file:
        reader = csv.DictReader(file)

        with AuditLogger("audit.log") as audit:
            for row in reader:
                try:
                    payment = process_payment(row)
                    valid_payments.append(payment)
                    audit.write(f"SUCCESS: {payment['payment_id']}\n")

                except InvalidAmountError as e:
                    failures.append(("InvalidAmountError", str(e)))
                    audit.write(f"FAILED: {e}\n")

                except ValidationError as e:
                    failures.append(("ValidationError", str(e)))
                    audit.write(f"FAILED: {e}\n")

                except ReconciliationError as e:
                    failures.append(("ReconciliationError", str(e)))
                    audit.write(f"FAILED: {e}\n")

                except PaymentError as e:
                    failures.append(("PaymentError", str(e)))
                    audit.write(f"FAILED: {e}\n")

                except KeyError as e:
                    failures.append(("KeyError", str(e)))
                    audit.write(f"FAILED: {e}\n")

    return valid_payments, failures


def generate_report(payments, failures):

    # Count failures by error type
    error_counts = Counter(
        error_type for error_type, message in failures
    )

    # Calculate total amount per payment mode
    mode_totals = defaultdict(float)

    for payment in payments:
        mode_totals[payment["mode"]] += payment["amount"]

    # Display results
    print("\nERROR SUMMARY")

    for error, count in error_counts.items():
        print(f"{error}: {count}")

    print("\nTOTAL AMOUNT PER PAYMENT MODE")

    for mode, total in mode_totals.items():
        print(f"{mode}: {total:.2f}")

    # Save report
    with open("error_report.txt", "w") as report:
        report.write("ERROR SUMMARY\n")

        for error, count in error_counts.items():
            report.write(f"{error}: {count}\n")

        report.write("\nTOTAL AMOUNT PER PAYMENT MODE\n")

        for mode, total in mode_totals.items():
            report.write(f"{mode}: {total:.2f}\n")


if __name__ == "__main__":

    payments, failures = read_payments()

    generate_report(payments, failures)

    print("\nTotal valid:", len(payments))
    print("Total failed:", len(failures))
