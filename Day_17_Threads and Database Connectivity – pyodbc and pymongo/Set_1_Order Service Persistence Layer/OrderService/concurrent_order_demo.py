
from concurrent.futures import ThreadPoolExecutor, as_completed
import pyodbc

from db_connection import get_connection


def place_order(order_number):

    customer_name = f"Customer_{order_number}"
    product_id = 103
    quantity = 1

    try:

        # Each execution creates its own connection
        with get_connection() as con:

            cursor = con.cursor()

            cursor.execute(
                "{CALL dbo.usp_PlaceOrder (?, ?, ?)}",
                (customer_name, product_id, quantity)
            )

            cursor.close()

        return f"{customer_name}: Order successful"

    except pyodbc.Error as error:

        return f"{customer_name}: Order failed - {error}"


def main():

    print("Starting concurrent order processing...\n")

    successful = 0
    failed = 0

    with ThreadPoolExecutor(max_workers=5) as executor:

        futures = [
            executor.submit(place_order, i)
            for i in range(1, 21)
        ]

        for future in as_completed(futures):

            result = future.result()
            print(result)

            if "successful" in result:
                successful += 1
            else:
                failed += 1

    print("\n--- Order Processing Summary ---")
    print("Total requests:", 20)
    print("Successful:", successful)
    print("Failed:", failed)


if __name__ == "__main__":
    main()
