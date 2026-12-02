
class Learner:

    def __init__(
        self,
        learner_id: int,
        name: str,
        course: str,
        seniority: int
    ):

        self.learner_id = learner_id
        self.name = name
        self.course = course
        self.seniority = seniority

    def __repr__(self):
        return (
            f"ID: {self.learner_id} | "
            f"Name: {self.name} | "
            f"Course: {self.course}"
        )


def remove_duplicates(learners: list[Learner]):

    unique_ids = set()
    unique_learners = []

    duplicate_count = 0

    for learner in learners:

        if learner.learner_id not in unique_ids:

            unique_ids.add(learner.learner_id)
            unique_learners.append(learner)

        else:
            duplicate_count += 1

    return unique_learners, duplicate_count


def run_task2():

    learners = [

        Learner(101, "Arun", "Python", 5),
        Learner(102, "Bala", "Java", 3),
        Learner(103, "Charan", "Python", 4),
        Learner(101, "Arun", "Python", 5),
        Learner(104, "Deepak", "Java", 2),
        Learner(102, "Bala", "Java", 3),
        Learner(105, "Ezhil", "Data Science", 4)

    ]

    print("Original Registrations:")

    for learner in learners:
        print(learner)

    unique_learners, duplicate_count = remove_duplicates(learners)

    print("\nRegistrations After Removing Duplicates:")

    for learner in unique_learners:
        print(learner)

    print("\nTotal Registrations:", len(learners))
    print("Unique Registrations:", len(unique_learners))
    print("Duplicates Removed:", duplicate_count)


if __name__ == "__main__":
    run_task2()
