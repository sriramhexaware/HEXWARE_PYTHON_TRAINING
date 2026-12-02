
class InvoiceLine:

    def __init__(self, item, quantity, price):
        self.item = item
        self.quantity = quantity
        self.price = price

    def __str__(self):
        return f"{self.item} - Rs.{self.price} x {self.quantity}"

    def __repr__(self):
        return f"InvoiceLine({self.item!r}, {self.quantity}, {self.price})"


class Invoice:

    def __init__(self, invoice_no, customer, items):
        self.invoice_no = invoice_no
        self.customer = customer
        self.items = items

    def __str__(self):
        return f"Invoice {self.invoice_no} for {self.customer}"

    def __repr__(self):
        return f"Invoice({self.invoice_no}, {self.customer!r}, {self.items!r})"


# Creating invoice lines
item1 = InvoiceLine("Laptop", 1, 55000)
item2 = InvoiceLine("Mouse", 2, 800)

# Creating invoice
invoice = Invoice(101, "Sriram", [item1, item2])


# Display
print("String Representation:")
print(invoice)
print(item1)

print("\nDeveloper Representation:")
print(repr(invoice))
print(repr(item1))

print("\nInvoice Items:")
print(invoice.items)
