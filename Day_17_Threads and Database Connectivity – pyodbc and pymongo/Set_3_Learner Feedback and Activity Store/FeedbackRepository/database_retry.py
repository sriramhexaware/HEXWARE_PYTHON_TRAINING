
import time
import pyodbc
from pymongo import MongoClient
from pymongo.errors import PyMongoError


MAX_RETRIES = 3
RETRY_DELAY = 2


def retry_database_operation(operation):

    for attempt in range(1, MAX_RETRIES + 1):

        try:
            return operation()

        except (pyodbc.Error, PyMongoError) as error:

            print(
                f"Database operation failed "
                f"(Attempt {attempt}/{MAX_RETRIES})."
            )

            if attempt == MAX_RETRIES:
                raise RuntimeError(
                    "Database operation failed after maximum retries."
                ) from error

            time.sleep(RETRY_DELAY)


def test_sql_connection():

    connection = None

    try:
        connection = pyodbc.connect(
            """
            DRIVER={ODBC Driver 18 for SQL Server};
            SERVER=localhost\\SQLEXPRESS;
            DATABASE=OrderServiceDB;
            Trusted_Connection=yes;
            TrustServerCertificate=yes;
            """,
            timeout=5
        )

        cursor = connection.cursor()

        try:
            cursor.execute("SELECT 1")
            return cursor.fetchone()[0]
        finally:
            cursor.close()

    finally:
        if connection is not None:
            connection.close()


def test_mongodb_connection():

    client = MongoClient(
        "mongodb://localhost:27017/",
        serverSelectionTimeoutMS=5000
    )

    try:
        client.admin.command("ping")
        return "MongoDB connected successfully"
    finally:
        client.close()


if __name__ == "__main__":

    print("--- SQL Server Connection ---")

    try:
        result = retry_database_operation(
            test_sql_connection
        )

        print("SQL Server result:", result)

    except RuntimeError as error:
        print("SQL Server error:", error)

    print("\n--- MongoDB Connection ---")

    try:
        result = retry_database_operation(
            test_mongodb_connection
        )

        print(result)

    except RuntimeError as error:
        print("MongoDB error:", error)
