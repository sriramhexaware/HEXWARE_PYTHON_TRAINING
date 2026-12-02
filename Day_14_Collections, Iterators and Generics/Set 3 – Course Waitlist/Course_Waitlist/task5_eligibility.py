
# Mandatory prerequisites
MANDATORY_COURSES = frozenset({
    "Python Basics",
    "SQL Basics",
    "Programming Fundamentals"
})


class Learner:

    def __init__(
        self,
        learner_id: int,
        name: str,
        completed_courses: set[str]
    ):

        self.learner_id = learner_id
        self.name = name
        self.completed_courses = completed_courses

    def __repr__(self):
        return (
            f"{self.learner_id} | "
            f"{self.name} | "
            f"{self.completed_courses}"
        )


class EligibilityChecker:

    def check_eligibility(self, learner: Learner) -> bool:

        return MANDATORY_COURSES.issubset(
            learner.completed_courses
        )

    def missing_courses(self, learner: Learner) -> set[str]:

        return MANDATORY_COURSES.difference(
            learner.completed_courses
        )

    def extra_courses(self, learner: Learner) -> set[str]:

        return learner.completed_courses.difference(
            MANDATORY_COURSES
        )


def run_task5():

    learners = [

        Learner(
            101,
            "Arun",
            {
                "Python Basics",
                "SQL Basics",
                "Programming Fundamentals",
                "Java Basics"
            }
        ),

        Learner(
            102,
            "Bala",
            {
                "Python Basics",
                "Programming Fundamentals"
            }
        ),

        Learner(
            103,
            "Charan",
            {
                "SQL Basics",
                "Programming Fundamentals"
            }
        ),

        Learner(
            104,
            "Deepak",
            {
                "Python Basics",
                "SQL Basics",
                "Programming Fundamentals"
            }
        )

    ]

    checker = EligibilityChecker()

    print("Advanced Python Course Eligibility\n")

    for learner in learners:

        print(f"Learner: {learner.name}")

        if checker.check_eligibility(learner):

            print("Status: Eligible")

        else:

            print("Status: Not Eligible")

            missing = checker.missing_courses(learner)

            print("Missing Prerequisites:", sorted(missing))

        extra = checker.extra_courses(learner)

        if extra:
            print("Other Completed Courses:", sorted(extra))

        print("-" * 45)


if __name__ == "__main__":
    run_task5()
