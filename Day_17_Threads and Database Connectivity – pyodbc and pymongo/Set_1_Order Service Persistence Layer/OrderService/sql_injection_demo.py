
from db_connection import get_connection


def vulnerable_search(customer_name):

    print("\n--- Vulnerable Query ---")

    query = f"""
        SELECT *
        FROM Orders
        WHERE CustomerName = '{customer_name}'
    """

    print("Executing query:")
    print(query)

    with get_connection() as con:

        cursor = con.cursor()
        cursor.execute(query)

        results = cursor.fetchall()

        for row in results:
            print(row)

        cursor.close()


def secure_search(customer_name):

    print("\n--- Secure Query ---")

    query = """
        SELECT *
        FROM Orders
        WHERE CustomerName = ?
    """

    print("Executing parameterised query")

    with get_connection() as con:

        cursor = con.cursor()

        cursor.execute(query, (customer_name,))

        results = cursor.fetchall()

        for row in results:
            print(row)

        cursor.close()


if __name__ == "__main__":

    malicious_input = "' OR 1=1 --"

    vulnerable_search(malicious_input)

    secure_search(malicious_input)
