
import pyodbc
from decimal import Decimal
from db_connection import get_connection


def execute_transfer(from_account, to_account, amount):

    try:
        with get_connection() as con:

            cursor = con.cursor()

            try:
                cursor.execute(
                    """
                    DECLARE @Status VARCHAR(200);

                    EXEC dbo.usp_BankTransfer
                        @FromAccount = ?,
                        @ToAccount = ?,
                        @Amount = ?,
                        @Status = @Status OUTPUT;

                    SELECT @Status;
                    """,
                    (from_account, to_account, amount)
                )

                result = cursor.fetchone()
                status = result[0]

                print("Transfer Status:", status)

            finally:
                cursor.close()

    except pyodbc.Error as error:
        print("Database error:", error)


if __name__ == "__main__":

    print("--- Successful Transfer ---")

    execute_transfer(
        1001,
        1002,
        Decimal("500.00")
    )

    print("\n--- Failed Transfer ---")

    execute_transfer(
        1001,
        9999,
        Decimal("1000.00")
    )
