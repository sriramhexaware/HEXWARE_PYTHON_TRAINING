
from learner_dao import LearnerDAO
from feedback_repository import FeedbackRepository


class LearnerService:

    def __init__(self):

        self.learner_dao = LearnerDAO()
        self.feedback_repository = FeedbackRepository()

    def get_learner_details(self, learner_id):

        learner = self.learner_dao.get_learner_progress(
            learner_id
        )

        if learner is None:
            print("Learner not found.")
            return None

        feedback = list(
            self.feedback_repository.collection.find(
                {"learner_id": learner_id},
                {
                    "_id": 0,
                    "rating": 1,
                    "comments": 1
                }
            )
        )

        learner["feedback"] = feedback

        return learner

    def close(self):
        self.feedback_repository.close()


if __name__ == "__main__":

    service = LearnerService()

    try:
        result = service.get_learner_details(101)

        print("\n--- Learner Details ---")

        print(result)

    finally:
        service.close()
