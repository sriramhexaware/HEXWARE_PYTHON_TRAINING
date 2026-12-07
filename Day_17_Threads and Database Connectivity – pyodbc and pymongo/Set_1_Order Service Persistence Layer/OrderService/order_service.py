
import pyodbc
from db_connection import get_connection


class OrderService:

    def place_order(self, customer_name, product_id, quantity):

        try:

            with get_connection() as con:

                cursor = con.cursor()

                cursor.execute(
                    "{CALL dbo.usp_PlaceOrder (?, ?, ?)}",
                    (customer_name, product_id, quantity)
                )

                cursor.close()

            print("Order placed successfully!")
            return True

        except pyodbc.Error as error:

            print("Order failed!")
            print("Reason:", error)
            return False

    def get_stock(self, product_id):

        with get_connection() as con:

            cursor = con.cursor()

            cursor.execute(
                "SELECT Stock FROM Products WHERE ProductID = ?",
                (product_id,)
            )

            result = cursor.fetchone()
            cursor.close()

            return result[0] if result else None


if __name__ == "__main__":

    service = OrderService()

    product_id = 102

    print("Initial stock:", service.get_stock(product_id))

    # Successful order
    print("\n--- Successful Order ---")
    service.place_order("Sriram", product_id, 2)

    print("Stock after order:", service.get_stock(product_id))

    # Insufficient stock
    print("\n--- Insufficient Stock ---")
    service.place_order("Arun", product_id, 100)

    print("Stock after failed order:", service.get_stock(product_id))
