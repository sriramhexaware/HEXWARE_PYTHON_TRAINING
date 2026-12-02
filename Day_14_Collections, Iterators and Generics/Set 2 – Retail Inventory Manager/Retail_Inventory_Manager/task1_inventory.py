
class InventoryManager:

    def __init__(self):
        self.inventory = {}

    # Add a product
    def add_product(self, sku: str, name: str,
                    category: str, stock: int,
                    price: float) -> bool:

        if sku in self.inventory:
            print(f"Product {sku} already exists")
            return False

        self.inventory[sku] = {
            "name": name,
            "category": category,
            "stock": stock,
            "price": price
        }

        print(f"Product {name} added successfully")
        return True

    # Update stock
    def update_product(self, sku: str, new_stock: int) -> bool:

        if sku not in self.inventory:
            print("Product not found")
            return False

        if new_stock < 0:
            print("Stock cannot be negative")
            return False

        self.inventory[sku]["stock"] = new_stock

        print(f"Stock updated for {sku}")
        return True

    # Remove a product
    def remove_product(self, sku: str) -> bool:

        if sku not in self.inventory:
            print("Product not found")
            return False

        del self.inventory[sku]

        print(f"Product {sku} removed successfully")
        return True

    # Display low-stock products
    def low_stock_products(self, threshold: int = 10):

        print("\nLow Stock Products:")

        for sku, product in self.inventory.items():

            if product["stock"] < threshold:
                print(
                    f"{sku} - {product['name']} "
                    f"- Stock: {product['stock']}"
                )

    # Display all products
    def display_inventory(self):

        print("\nComplete Inventory:")

        for sku, product in self.inventory.items():
            print(
                f"{sku} | {product['name']} | "
                f"{product['category']} | "
                f"{product['stock']} | "
                f"Rs.{product['price']}"
            )


if __name__ == "__main__":

    inventory = InventoryManager()

    inventory.add_product("P101", "Laptop", "Electronics", 5, 55000)
    inventory.add_product("P102", "Mouse", "Electronics", 25, 500)
    inventory.add_product("P103", "Chair", "Furniture", 8, 2500)
    inventory.add_product("P104", "Keyboard", "Electronics", 15, 1200)

    inventory.display_inventory()

    inventory.update_product("P101", 20)

    inventory.remove_product("P103")

    inventory.low_stock_products(threshold=10)
