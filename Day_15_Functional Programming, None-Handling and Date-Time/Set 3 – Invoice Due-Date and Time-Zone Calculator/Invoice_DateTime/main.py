from datetime import datetime, timezone, date

from models.invoice import Invoice

from services.invoice_service import (
    calculate_due_date,
    calculate_overdue_days,
    find_invoice_by_id,
    get_invoice_amount,
    sort_invoices
)

from utils.date_utils import (
    convert_timezone,
    next_working_day
)


invoices = [
    Invoice(101, "Arun", 5000, date(2026, 10, 1)),
    Invoice(102, "Bala", 8000, date(2026, 10, 15)),
    Invoice(103, "Charan", 12000, date(2026, 11, 1)),
    Invoice(104, "David", 15000, date(2026, 10, 1)),
    Invoice(105, "Ezhil", 3000, date(2026, 11, 20))
]

current_date = date(2026, 12, 3)


# Due date and overdue calculation
print("Invoice Due Dates:")

for invoice in invoices:
    due_date = calculate_due_date(invoice)
    overdue_days = calculate_overdue_days(due_date, current_date)

    print(invoice.invoice_id, due_date, overdue_days)


# Timezone conversion
invoice_time = datetime(
    2026, 12, 3, 10, 30,
    tzinfo=timezone.utc
)

utc_time, india_time, new_york_time = convert_timezone(invoice_time)

print("\nTimezone Conversion:")
print("UTC:", utc_time)
print("India:", india_time)
print("New York:", new_york_time)


# Next working day
holidays = {
    date(2026, 12, 7),
    date(2026, 12, 8)
}

print("\nNext Working Day:")
print(next_working_day(date(2026, 12, 4), holidays))


# Invoice search
print("\nInvoice Search:")

if invoice := find_invoice_by_id(101, invoices):
    print("Found:", invoice.customer_name)
else:
    print("Invoice not found")


if invoice := find_invoice_by_id(999, invoices):
    print("Found:", invoice.customer_name)
else:
    print("Invoice not found")


amount = get_invoice_amount(102, invoices)

if amount is not None:
    print("Invoice Amount:", amount)


# Invoice sorting
print("\nSorted Invoices:")

sorted_invoices = sort_invoices(invoices, current_date)

for invoice in sorted_invoices:
    due_date = calculate_due_date(invoice)
    overdue_days = calculate_overdue_days(due_date, current_date)

    print(
        invoice.invoice_id,
        invoice.customer_name,
        invoice.amount,
        overdue_days
    )