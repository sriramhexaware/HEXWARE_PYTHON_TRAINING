
import threading
import time


balance = 10000

lock = threading.Lock()


def deposit():

    global balance

    for _ in range(1000):

        with lock:

            current_balance = balance

            time.sleep(0.0001)

            balance = current_balance + 10


def main():

    global balance

    threads = []

    for _ in range(10):

        thread = threading.Thread(target=deposit)
        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()

    print("Expected Balance:", 20000)
    print("Actual Balance:", balance)


if __name__ == "__main__":
    main()
