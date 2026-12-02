
from typing import Protocol


# Protocol
class Printable(Protocol):

    def print_details(self) -> None:
        ...


# Class 1
class Invoice:

    def print_details(self) -> None:
        print("Invoice No: 101")
        print("Customer: Sriram")


# Class 2
class Report:

    def print_details(self) -> None:
        print("Report: Monthly Sales")
        print("Total Sales: Rs.50000")


# Common function
def display(obj: Printable) -> None:
    obj.print_details()


invoice = Invoice()
report = Report()

display(invoice)

print()

display(report)
