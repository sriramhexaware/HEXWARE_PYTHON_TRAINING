
import time
from concurrent.futures import ThreadPoolExecutor
from pymongo import MongoClient


MONGO_URI = "mongodb://localhost:27017/"


def get_feedback(learner_id):

    client = MongoClient(
        MONGO_URI,
        serverSelectionTimeoutMS=5000
    )

    try:
        collection = client["LearnerDB"]["Feedback"]

        feedback = list(
            collection.find(
                {"learner_id": learner_id},
                {
                    "_id": 0,
                    "rating": 1,
                    "comments": 1
                }
            )
        )

        return learner_id, feedback

    finally:
        client.close()


def sequential_execution(learner_ids):

    results = []

    start = time.perf_counter()

    for learner_id in learner_ids:
        results.append(get_feedback(learner_id))

    end = time.perf_counter()

    return results, end - start


def concurrent_execution(learner_ids):

    start = time.perf_counter()

    with ThreadPoolExecutor(max_workers=10) as executor:

        results = list(
            executor.map(get_feedback, learner_ids)
        )

    end = time.perf_counter()

    return results, end - start


if __name__ == "__main__":

    learner_ids = list(range(101, 151))

    print("--- Sequential Execution ---")

    sequential_results, sequential_time = sequential_execution(
        learner_ids
    )

    print("Learners processed:", len(sequential_results))
    print("Time:", round(sequential_time, 4), "seconds")

    print("\n--- Concurrent Execution ---")

    concurrent_results, concurrent_time = concurrent_execution(
        learner_ids
    )

    print("Learners processed:", len(concurrent_results))
    print("Time:", round(concurrent_time, 4), "seconds")

    print("\n--- Performance Comparison ---")

    print("Sequential:", round(sequential_time, 4), "seconds")
    print("Concurrent:", round(concurrent_time, 4), "seconds")

    if concurrent_time < sequential_time:
        print("Concurrent execution was faster.")
    else:
        print("Concurrent execution was not faster in this run.")
