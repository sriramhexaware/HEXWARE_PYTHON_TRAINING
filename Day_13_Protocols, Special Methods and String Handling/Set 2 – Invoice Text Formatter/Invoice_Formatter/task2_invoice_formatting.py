
# Invoice details

company = "ABC Technologies"
invoice_no = 101
customer = "Sriram"

items = [
    ("Laptop", 1, 55000),
    ("Keyboard", 2, 1500),
    ("Mouse", 1, 800)
]

total = sum(quantity * price for name, quantity, price in items)

tax = total * 0.18
grand_total = total + tax


# Invoice template
invoice = f"""
========================================
          {company}
========================================

Invoice No : {invoice_no}
Customer   : {customer}

----------------------------------------
{'Item':<15}{'Qty':>5}{'Price':>12}
----------------------------------------
"""

for name, quantity, price in items:
    invoice += f"{name:<15}{quantity:>5}{price:>12,}\n"

invoice += f"""----------------------------------------
Subtotal             Rs.{total:>10,}
GST (18%)            Rs.{tax:>10,.2f}
----------------------------------------
Grand Total          Rs.{grand_total:>10,.2f}
========================================
"""

print(invoice)
