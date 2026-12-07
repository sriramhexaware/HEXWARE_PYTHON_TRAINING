
from db_connection import get_connection


def fetch_one():

    print("\n--- FETCHONE ---")

    with get_connection() as con:

        cursor = con.cursor()

        cursor.execute(
            "SELECT * FROM vw_order_summary ORDER BY OrderID"
        )

        result = cursor.fetchone()

        print(result)

        cursor.close()


def fetch_many():

    print("\n--- FETCHMANY ---")

    with get_connection() as con:

        cursor = con.cursor()

        cursor.execute(
            "SELECT * FROM vw_order_summary ORDER BY OrderID"
        )

        results = cursor.fetchmany(3)

        for row in results:
            print(row)

        cursor.close()


def fetch_all():

    print("\n--- FETCHALL ---")

    with get_connection() as con:

        cursor = con.cursor()

        cursor.execute(
            "SELECT * FROM vw_order_summary ORDER BY OrderID"
        )

        results = cursor.fetchall()

        for row in results:
            print(row)

        cursor.close()


if __name__ == "__main__":

    fetch_one()

    fetch_many()

    fetch_all()
