from datetime import datetime


class Invoice:
    def __init__(self, invoice_id, customer_name, amount, invoice_date):
        self.invoice_id = invoice_id
        self.customer_name = customer_name
        self.amount = amount
        self.invoice_date = invoice_date