from datetime import timedelta
from models.invoice import Invoice


def calculate_due_date(invoice):
    return invoice.invoice_date + timedelta(days=30)


def calculate_overdue_days(due_date, current_date):
    if current_date <= due_date:
        return 0

    return (current_date - due_date).days


def find_invoice_by_id(
    invoice_id: int,
    invoices: list[Invoice]
) -> Invoice | None:

    for invoice in invoices:
        if invoice.invoice_id == invoice_id:
            return invoice

    return None


def get_invoice_amount(
    invoice_id: int,
    invoices: list[Invoice]
) -> float | None:

    invoice = find_invoice_by_id(invoice_id, invoices)

    if invoice is None:
        return None

    return invoice.amount


def sort_invoices(invoices, current_date):
    return sorted(
        invoices,
        key=lambda invoice: (
            calculate_overdue_days(
                calculate_due_date(invoice),
                current_date
            ),
            invoice.amount
        ),
        reverse=True
    )