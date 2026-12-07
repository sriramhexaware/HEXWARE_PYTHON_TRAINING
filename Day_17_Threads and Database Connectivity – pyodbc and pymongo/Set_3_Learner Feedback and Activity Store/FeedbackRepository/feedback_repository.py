
from pymongo import MongoClient
from pymongo.errors import PyMongoError


class FeedbackRepository:

    def __init__(self):

        self.client = MongoClient(
            "mongodb://localhost:27017/",
            serverSelectionTimeoutMS=5000
        )

        self.database = self.client["LearnerDB"]
        self.collection = self.database["Feedback"]

    def insert_feedback(self, learner_id, rating, comments):

        try:
            feedback = {
                "learner_id": learner_id,
                "rating": rating,
                "comments": comments
            }

            result = self.collection.insert_one(feedback)

            print("Feedback inserted:", result.inserted_id)

        except PyMongoError as error:
            print("Insert failed:", error)

    def get_feedback(self, learner_id):

        try:
            query = {"learner_id": learner_id}

            projection = {
                "_id": 0,
                "learner_id": 1,
                "rating": 1,
                "comments": 1
            }

            results = self.collection.find(
                query,
                projection
            )

            print("\nFeedback records:")

            for record in results:
                print(record)

        except PyMongoError as error:
            print("Fetch failed:", error)

    def update_feedback(self, learner_id, new_rating):

        try:
            result = self.collection.update_one(
                {"learner_id": learner_id},
                {"$set": {"rating": new_rating}}
            )

            print("Modified records:", result.modified_count)

        except PyMongoError as error:
            print("Update failed:", error)

    def delete_feedback(self, learner_id):

        try:
            result = self.collection.delete_one(
                {"learner_id": learner_id}
            )

            print("Deleted records:", result.deleted_count)

        except PyMongoError as error:
            print("Delete failed:", error)

    def close(self):
        self.client.close()


if __name__ == "__main__":

    repository = FeedbackRepository()

    try:
        # Insert
        repository.insert_feedback(
            101,
            5,
            "Excellent Python training"
        )

        # Fetch
        repository.get_feedback(101)

        # Update
        repository.update_feedback(101, 4)

        # Fetch updated record
        repository.get_feedback(101)

        # Delete
        repository.delete_feedback(101)

    finally:
        repository.close()
