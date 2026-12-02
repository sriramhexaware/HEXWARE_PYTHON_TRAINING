
from functools import total_ordering


class Product:

    def __init__(self, sku: str, name: str,
                 category: str, stock: int, price: float):

        self.sku = sku
        self.name = name
        self.category = category
        self.stock = stock
        self.price = price

    def __repr__(self):
        return (
            f"{self.sku} | {self.name} | "
            f"{self.category} | Stock: {self.stock}"
        )


# Sample products
products = [
    Product("P101", "Laptop", "Electronics", 10, 55000),
    Product("P102", "Mouse", "Electronics", 30, 500),
    Product("P103", "Keyboard", "Electronics", 30, 1200),
    Product("P104", "Chair", "Furniture", 15, 2500),
    Product("P105", "Table", "Furniture", 25, 5000),
    Product("P106", "Sofa", "Furniture", 25, 15000),
    Product("P107", "Bottle", "Accessories", 50, 300)
]


# Sort by:
# 1. Category ascending
# 2. Stock descending
# 3. Name ascending

sorted_products = sorted(
    products,
    key=lambda p: (p.category, -p.stock, p.name)
)


print("Products Sorted by Category, Stock and Name:\n")

for product in sorted_products:
    print(product)


# Part 2 - total_ordering demonstration

@total_ordering
class ComparableProduct:

    def __init__(self, name: str, price: float):
        self.name = name
        self.price = price

    def __eq__(self, other):

        if not isinstance(other, ComparableProduct):
            return NotImplemented

        return self.price == other.price

    def __lt__(self, other):

        if not isinstance(other, ComparableProduct):
            return NotImplemented

        return self.price < other.price

    def __repr__(self):
        return f"{self.name} - Rs.{self.price}"


p1 = ComparableProduct("Mouse", 500)
p2 = ComparableProduct("Keyboard", 1200)
p3 = ComparableProduct("Headphones", 800)

print("\nTotal Ordering Demonstration:")

print("p1 < p2:", p1 < p2)
print("p1 > p2:", p1 > p2)
print("p1 <= p3:", p1 <= p3)
print("p2 >= p3:", p2 >= p3)
print("p1 == p2:", p1 == p2)

print("\nSorted by Price:")
print(sorted([p1, p2, p3]))
