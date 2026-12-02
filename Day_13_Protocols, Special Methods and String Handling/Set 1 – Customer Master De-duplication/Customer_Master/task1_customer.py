
class Customer:

    def __init__(self, name, email):
        self.name = name
        self.email = email.strip().lower()

    def __eq__(self, other):
        return self.email == other.email

    def __hash__(self):
        return hash(self.email)

    def __str__(self):
        return f"{self.name} - {self.email}"

    def __repr__(self):
        return f"Customer({self.name!r}, {self.email!r})"


c1 = Customer("Sriram", "Sriram@gmail.com")
c2 = Customer("Arun", "arun@gmail.com")
c3 = Customer("Sriram N", " sriram@gmail.com ")

customers = [c1, c2, c3]

unique_customers = set(customers)

print("Original Count:", len(customers))
print("Unique Count:", len(unique_customers))

for customer in unique_customers:
    print(customer)

print(repr(c1))
