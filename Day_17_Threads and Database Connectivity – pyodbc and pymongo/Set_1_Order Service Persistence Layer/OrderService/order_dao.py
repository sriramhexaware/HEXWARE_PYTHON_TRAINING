
from db_connection import get_connection


class OrderDAO:

    def create(self, customer_name, product_id, quantity):

        query = """
            INSERT INTO Orders
            (CustomerName, ProductID, Quantity)
            VALUES (?, ?, ?)
        """

        with get_connection() as con:
            cursor = con.cursor()

            cursor.execute(
                query,
                (customer_name, product_id, quantity)
            )

            con.commit()
            print("Order created successfully!")

            cursor.close()

    def get_by_id(self, order_id):

        query = """
            SELECT *
            FROM Orders
            WHERE OrderID = ?
        """

        with get_connection() as con:
            cursor = con.cursor()

            cursor.execute(query, (order_id,))
            result = cursor.fetchone()

            cursor.close()

            return result

    def update_status(self, order_id, status):

        query = """
            UPDATE Orders
            SET OrderStatus = ?
            WHERE OrderID = ?
        """

        with get_connection() as con:
            cursor = con.cursor()

            cursor.execute(query, (status, order_id))
            con.commit()

            print("Order status updated!" if cursor.rowcount > 0
                  else "Order not found.")

            cursor.close()

    def delete(self, order_id):

        query = """
            DELETE FROM Orders
            WHERE OrderID = ?
        """

        with get_connection() as con:
            cursor = con.cursor()

            cursor.execute(query, (order_id,))
            con.commit()

            print("Order deleted!" if cursor.rowcount > 0
                  else "Order not found.")

            cursor.close()

    def list(self):

        query = """
            SELECT *
            FROM Orders
            ORDER BY OrderID
        """

        with get_connection() as con:
            cursor = con.cursor()

            cursor.execute(query)
            results = cursor.fetchall()

            cursor.close()

            return results
