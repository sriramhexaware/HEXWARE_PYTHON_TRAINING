
from typing import TypeVar, Generic


# Create a generic type variable
T = TypeVar("T")


# Product class
class Product:

    def __init__(self, product_id: int,
                 name: str, price: float):

        self.product_id = product_id
        self.name = name
        self.price = price

    def __repr__(self):
        return (
            f"Product(ID={self.product_id}, "
            f"Name={self.name}, Price={self.price})"
        )


# Supplier class
class Supplier:

    def __init__(self, supplier_id: int,
                 name: str, location: str):

        self.supplier_id = supplier_id
        self.name = name
        self.location = location

    def __repr__(self):
        return (
            f"Supplier(ID={self.supplier_id}, "
            f"Name={self.name}, Location={self.location})"
        )


# Generic Repository
class Repository(Generic[T]):

    def __init__(self):
        self.data: list[T] = []

    # Add an object
    def add(self, item: T) -> None:
        self.data.append(item)

    # Get all objects
    def get_all(self) -> list[T]:
        return self.data

    # Find an object using an ID
    def find_by_id(self, item_id: int):

        for item in self.data:

            if hasattr(item, "product_id"):
                if item.product_id == item_id:
                    return item

            elif hasattr(item, "supplier_id"):
                if item.supplier_id == item_id:
                    return item

        return None

    # Remove an object using an ID
    def remove(self, item_id: int) -> bool:

        item = self.find_by_id(item_id)

        if item is None:
            return False

        self.data.remove(item)
        return True


if __name__ == "__main__":

    # Product repository
    product_repo = Repository[Product]()

    product_repo.add(Product(101, "Laptop", 55000))
    product_repo.add(Product(102, "Mouse", 500))
    product_repo.add(Product(103, "Keyboard", 1200))

    print("Product Repository:")
    for product in product_repo.get_all():
        print(product)

    print("\nFinding Product:")
    print(product_repo.find_by_id(102))

    print("\nRemoving Product 103:")
    print(product_repo.remove(103))

    print("\nUpdated Product Repository:")
    print(product_repo.get_all())


    # Supplier repository
    supplier_repo = Repository[Supplier]()

    supplier_repo.add(Supplier(201, "ABC Traders", "Chennai"))
    supplier_repo.add(Supplier(202, "XYZ Suppliers", "Coimbatore"))

    print("\nSupplier Repository:")
    for supplier in supplier_repo.get_all():
        print(supplier)

    print("\nFinding Supplier:")
    print(supplier_repo.find_by_id(201))

    print("\nRemoving Supplier 202:")
    print(supplier_repo.remove(202))

    print("\nUpdated Supplier Repository:")
    print(supplier_repo.get_all())
