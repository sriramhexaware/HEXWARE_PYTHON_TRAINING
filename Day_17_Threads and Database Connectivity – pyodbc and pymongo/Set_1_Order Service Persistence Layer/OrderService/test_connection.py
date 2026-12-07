
from db_connection import get_connection


def test_connection():

    with get_connection() as con:

        cursor = con.cursor()

        cursor.execute("SELECT DB_NAME()")

        result = cursor.fetchone()

        print("Connected successfully!")
        print("Database:", result[0])

        cursor.close()


if __name__ == "__main__":
    test_connection()
