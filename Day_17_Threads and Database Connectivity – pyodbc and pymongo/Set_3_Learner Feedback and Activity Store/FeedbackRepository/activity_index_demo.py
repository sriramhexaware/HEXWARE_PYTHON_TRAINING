
from pymongo import MongoClient, ASCENDING
from datetime import datetime, timedelta, timezone


client = MongoClient(
    "mongodb://localhost:27017/",
    serverSelectionTimeoutMS=5000
)

database = client["LearnerDB"]
collection = database["ActivityLogs"]


try:
    # Unique index
    collection.create_index(
        [("activity_id", ASCENDING)],
        unique=True
    )

    print("Unique index created.")

    # TTL index: delete logs after 30 days
    collection.create_index(
        [("created_at", ASCENDING)],
        expireAfterSeconds=30 * 24 * 60 * 60
    )

    print("TTL index created.")

    # Insert sample activity
    activity = {
        "activity_id": "ACT101",
        "learner_id": 101,
        "activity": "Completed Python assignment",
        "created_at": datetime.now(timezone.utc)
    }

    result = collection.insert_one(activity)

    print("Activity inserted:", result.inserted_id)

    # Verify indexes
    print("\n--- Available Indexes ---")

    for index in collection.list_indexes():
        print(index)

finally:
    client.close()
