
class Learner:

    def __init__(
        self,
        learner_id: int,
        name: str,
        course: str,
        score: float
    ):

        self.learner_id = learner_id
        self.name = name
        self.course = course
        self.score = score

    def __repr__(self):
        return (
            f"{self.learner_id} | "
            f"{self.name} | "
            f"{self.course} | "
            f"{self.score}"
        )


# Generator function
def learner_batches(learners: list[Learner],
                    batch_size: int):

    if batch_size <= 0:
        raise ValueError("Batch size must be positive")

    for i in range(0, len(learners), batch_size):

        yield learners[i:i + batch_size]


def run_task4():

    learners = [

        Learner(101, "Arun", "Python", 85),
        Learner(102, "Bala", "Java", 90),
        Learner(103, "Charan", "Python", 95),
        Learner(104, "Deepak", "Java", 80),
        Learner(105, "Ezhil", "Data Science", 88),
        Learner(106, "Gokul", "Python", 92),
        Learner(107, "Hari", "Java", 75),
        Learner(108, "Indhu", "Data Science", 96),
        Learner(109, "Jeeva", "Python", 89),
        Learner(110, "Karthik", "Java", 84)

    ]

    batch_size = 3

    generator = learner_batches(learners, batch_size)

    batch_number = 1

    print("Processing Learners in Batches:\n")

    for batch in generator:

        print(f"Batch {batch_number}:")

        for learner in batch:
            print(learner)

        print("-" * 40)

        batch_number += 1


if __name__ == "__main__":
    run_task4()
