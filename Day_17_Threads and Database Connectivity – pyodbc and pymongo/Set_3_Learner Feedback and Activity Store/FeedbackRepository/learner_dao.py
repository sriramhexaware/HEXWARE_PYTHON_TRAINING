
from db_connection import get_connection


class LearnerDAO:

    def get_learner_progress(self, learner_id):

        with get_connection() as con:

            cursor = con.cursor()

            try:
                cursor.execute(
                    """
                    SELECT LearnerID, LearnerName, Course, Progress
                    FROM vw_LearnerProgress
                    WHERE LearnerID = ?
                    """,
                    (learner_id,)
                )

                row = cursor.fetchone()

                if row is None:
                    return None

                return {
                    "learner_id": row[0],
                    "learner_name": row[1],
                    "course": row[2],
                    "progress": row[3]
                }

            finally:
                cursor.close()
