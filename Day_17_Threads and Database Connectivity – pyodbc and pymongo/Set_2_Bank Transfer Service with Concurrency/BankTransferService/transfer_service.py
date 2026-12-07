
import pyodbc
from decimal import Decimal
from db_connection import get_connection


class TransferService:

    def transfer(self, from_account, to_account, amount):

        if amount <= 0:
            print("Amount must be greater than zero.")
            return False

        if from_account == to_account:
            print("Cannot transfer to the same account.")
            return False

        try:
            with get_connection() as con:

                cursor = con.cursor()

                try:
                    # Step 1: Debit source account
                    debit_query = """
                        UPDATE Accounts
                        SET Balance = Balance - ?
                        WHERE AccountID = ?
                        AND Balance >= ?
                    """

                    cursor.execute(
                        debit_query,
                        (amount, from_account, amount)
                    )

                    if cursor.rowcount == 0:
                        raise ValueError(
                            "Insufficient balance or source account not found."
                        )

                    # Step 2: Credit destination account
                    credit_query = """
                        UPDATE Accounts
                        SET Balance = Balance + ?
                        WHERE AccountID = ?
                    """

                    cursor.execute(
                        credit_query,
                        (amount, to_account)
                    )

                    if cursor.rowcount == 0:
                        raise ValueError(
                            "Destination account not found."
                        )

                    # Step 3: Record transaction
                    history_query = """
                        INSERT INTO TransferHistory
                        (FromAccount, ToAccount, Amount)
                        VALUES (?, ?, ?)
                    """

                    cursor.execute(
                        history_query,
                        (from_account, to_account, amount)
                    )

                    # Step 4: Commit transaction
                    con.commit()

                except Exception:
                    # Rollback before connection closes
                    con.rollback()
                    raise

                finally:
                    # Close cursor before leaving connection context
                    cursor.close()

            print("Transfer completed successfully!")
            return True

        except (pyodbc.Error, ValueError) as error:
            print("Transfer failed!")
            print("Reason:", error)
            return False


def display_accounts():

    print("\n--- Account Balances ---")

    with get_connection() as con:
        cursor = con.cursor()

        try:
            cursor.execute("""
                SELECT AccountID, AccountHolder, Balance
                FROM Accounts
                ORDER BY AccountID
            """)

            for row in cursor.fetchall():
                print(row)

        finally:
            cursor.close()


if __name__ == "__main__":

    service = TransferService()

    display_accounts()

    print("\n--- Successful Transfer ---")

    service.transfer(
        1001,
        1002,
        Decimal("2000.00")
    )

    display_accounts()

    print("\n--- Insufficient Balance Test ---")

    service.transfer(
        1001,
        1002,
        Decimal("50000.00")
    )

    display_accounts()
