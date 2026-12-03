
import csv
from datetime import datetime
from itertools import groupby, chain, islice
from collections import defaultdict
from functools import reduce
import time
import tracemalloc


def read_logs(filename):

    with open(filename, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            try:
                timestamp = datetime.strptime(
                    row["timestamp"],
                    "%Y-%m-%d %H:%M:%S"
                )

                yield {
                    "timestamp": timestamp,
                    "level": row["level"],
                    "service": row["service"],
                    "message": row["message"],
                    "response_time": int(row["response_time"])
                }

            except (ValueError, KeyError, TypeError):
                print("Skipping malformed record:", row)
def compare_processing():

    logs = [
        {
            "service": "Auth",
            "level": "ERROR" if i % 5 == 0 else "INFO",
            "response_time": i % 500
        }
        for i in range(100000)
    ]

    # List comprehension
    tracemalloc.start()
    start = time.perf_counter()

    errors = [
        log for log in logs
        if log["level"] == "ERROR"
    ]

    comprehension_time = time.perf_counter() - start
    comprehension_memory = tracemalloc.get_traced_memory()[1]
    tracemalloc.stop()

    # Explicit loop
    tracemalloc.start()
    start = time.perf_counter()

    loop_errors = []

    for log in logs:
        if log["level"] == "ERROR":
            loop_errors.append(log)

    loop_time = time.perf_counter() - start
    loop_memory = tracemalloc.get_traced_memory()[1]
    tracemalloc.stop()

    print("Comprehension")
    print("Records:", len(errors))
    print("Time:", round(comprehension_time, 6), "seconds")
    print("Memory:", comprehension_memory, "bytes")

    print("\nExplicit Loop")
    print("Records:", len(loop_errors))
    print("Time:", round(loop_time, 6), "seconds")
    print("Memory:", loop_memory, "bytes")

    print("\nResults match:", errors == loop_errors)


def error_count_per_hour(logs):

    errors = [log for log in logs if log["level"] == "ERROR"]

    errors.sort(key=lambda log: log["timestamp"].hour)

    for hour, records in groupby(
        errors,
        key=lambda log: log["timestamp"].hour
    ):
        print(f"Hour {hour}: {len(list(records))} errors")


def first_ten_errors(logs):

    errors = [log for log in logs if log["level"] == "ERROR"]

    for error in islice(chain(errors[:3], errors[3:]), 10):
        print(error)


def group_errors_by_service(logs):

    service_errors = defaultdict(list)

    for log in logs:
        if log["level"] == "ERROR":
            service_errors[log["service"]].append(log)

    return service_errors


def average_response_time(logs):

    service_times = defaultdict(list)

    for log in logs:
        service_times[log["service"]].append(log["response_time"])

    averages = {
        service: sum(times) / len(times)
        for service, times in service_times.items()
    }

    return averages

def compare_max_response_time(logs):

    response_times = [
        log["response_time"] for log in logs
    ]

    maximum_reduce = reduce(
        lambda a, b: a if a > b else b,
        response_times
    )

    maximum_builtin = max(response_times)

    print("Maximum using reduce():", maximum_reduce)
    print("Maximum using max():", maximum_builtin)

    print("Results match:", maximum_reduce == maximum_builtin)


if __name__ == "__main__":

    print("\nCOMPREHENSION VS LOOP")

    compare_processing()

    print("\nMAXIMUM RESPONSE TIME")



    logs = list(read_logs("server.csv"))
    compare_max_response_time(logs)

    print("\nERROR COUNT PER HOUR")
    error_count_per_hour(logs)

    print("\nERRORS GROUPED BY SERVICE")

    grouped_errors = group_errors_by_service(logs)

    for service, errors in grouped_errors.items():
        print(service, ":", len(errors), "errors")

    print("\nAVERAGE RESPONSE TIME PER SERVICE")

    averages = average_response_time(logs)

    for service, average in averages.items():
        print(service, ":", round(average, 2), "ms")
