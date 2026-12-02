
class Customer:

    def __init__(self, name, email, phone):
        self.name = name
        self.email = email
        self.phone = phone

    # Alternative constructor
    @classmethod
    def from_csv_line(cls, line):
        name, email, phone = line.split(",")
        return cls(name, email, phone)

    # Validation helper
    @staticmethod
    def validate_email(email):
        return "@" in email and "." in email.split("@")[-1]

    def display(self):
        print("Name:", self.name)
        print("Email:", self.email)
        print("Phone:", self.phone)


# Creating object using alternative constructor
customer = Customer.from_csv_line(
    "Sriram,sriram@gmail.com,9876543210"
)

customer.display()

# Calling static method
print("\nEmail Valid:", Customer.validate_email(customer.email))
print("Invalid Email:", Customer.validate_email("sriram@gmail"))
