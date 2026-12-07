
import threading
import queue
import time
from decimal import Decimal
from transfer_service import TransferService


transfer_queue = queue.Queue()

service = TransferService()


def producer():

    requests = [
        (1001, 1002, Decimal("100")),
        (1002, 1001, Decimal("200")),
        (1001, 1002, Decimal("300")),
        (1002, 1001, Decimal("150")),
        (1001, 1002, Decimal("500"))
    ]

    for request in requests:

        transfer_queue.put(request)

        print("Produced:", request)

        time.sleep(0.5)

    # Add termination signals for both workers
    transfer_queue.put(None)
    transfer_queue.put(None)


def consumer(worker_id):

    while True:

        request = transfer_queue.get()

        try:
            if request is None:
                print(f"Worker {worker_id}: Stopping.")
                break

            from_account, to_account, amount = request

            print(f"\nWorker {worker_id} processing:", request)

            service.transfer(
                from_account,
                to_account,
                amount
            )

        finally:
            transfer_queue.task_done()


if __name__ == "__main__":

    producer_thread = threading.Thread(target=producer)

    workers = [
        threading.Thread(target=consumer, args=(1,)),
        threading.Thread(target=consumer, args=(2,))
    ]

    # Start consumers first
    for worker in workers:
        worker.start()

    # Start producer
    producer_thread.start()

    # Wait for producer
    producer_thread.join()

    # Wait until every queued item is processed
    transfer_queue.join()

    # Wait for workers to stop
    for worker in workers:
        worker.join()

    print("\nAll transfer requests processed.")

    print("\n--- Final Account Balances ---")

    from db_connection import get_connection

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
