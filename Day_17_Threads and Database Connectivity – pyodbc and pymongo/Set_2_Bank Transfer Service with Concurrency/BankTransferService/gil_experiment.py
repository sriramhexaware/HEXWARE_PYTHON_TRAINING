
import time
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor


# Simulate I/O-bound work
def io_task(task_id):

    time.sleep(1)

    return f"I/O Task {task_id} completed"


# Simulate CPU-bound work
def cpu_task(number):

    total = 0

    for i in range(number):
        total += i * i

    return total


def measure_execution(label, executor_type, function, tasks):

    start = time.perf_counter()

    if executor_type == "sequential":

        results = [function(task) for task in tasks]

    else:

        with executor_type(max_workers=4) as executor:

            results = list(executor.map(function, tasks))

    end = time.perf_counter()

    duration = end - start

    print(f"{label:<25} {duration:.4f} seconds")

    return duration


def run_io_experiment():

    print("\n========== I/O-BOUND EXPERIMENT ==========")

    tasks = [1, 2, 3, 4]

    measure_execution(
        "Sequential",
        "sequential",
        io_task,
        tasks
    )

    measure_execution(
        "ThreadPoolExecutor",
        ThreadPoolExecutor,
        io_task,
        tasks
    )

    measure_execution(
        "ProcessPoolExecutor",
        ProcessPoolExecutor,
        io_task,
        tasks
    )


def run_cpu_experiment():

    print("\n========== CPU-BOUND EXPERIMENT ==========")

    tasks = [1_000_000] * 4

    measure_execution(
        "Sequential",
        "sequential",
        cpu_task,
        tasks
    )

    measure_execution(
        "ThreadPoolExecutor",
        ThreadPoolExecutor,
        cpu_task,
        tasks
    )

    measure_execution(
        "ProcessPoolExecutor",
        ProcessPoolExecutor,
        cpu_task,
        tasks
    )


if __name__ == "__main__":

    run_io_experiment()

    run_cpu_experiment()
