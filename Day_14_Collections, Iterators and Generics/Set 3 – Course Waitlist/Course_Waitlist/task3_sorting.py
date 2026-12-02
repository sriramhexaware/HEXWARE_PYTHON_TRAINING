
from functools import total_ordering


# Learner class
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


# Sample data
learners = [

    Learner(101, "Arun", "Python", 85),
    Learner(102, "Bala", "Java", 90),
    Learner(103, "Charan", "Python", 95),
    Learner(104, "Deepak", "Java", 90),
    Learner(105, "Ezhil", "Data Science", 88),
    Learner(106, "Gokul", "Python", 85),
    Learner(107, "Hari", "Data Science", 95)

]


# Part 1: Key-based sorting
def sort_using_key(learners):

    return sorted(
        learners,
        key=lambda learner: (
            learner.course,
            -learner.score,
            learner.name
        )
    )


print("Sorting Using Key Function:\n")

sorted_learners = sort_using_key(learners)

for learner in sorted_learners:
    print(learner)


# Part 2: Comparator-style sorting using total_ordering

@total_ordering
class ComparableLearner:

    def __init__(
        self,
        name: str,
        course: str,
        score: float
    ):

        self.name = name
        self.course = course
        self.score = score

    def __eq__(self, other):

        if not isinstance(other, ComparableLearner):
            return NotImplemented

        return (
            self.course,
            self.score,
            self.name
        ) == (
            other.course,
            other.score,
            other.name
        )

    def __lt__(self, other):

        if not isinstance(other, ComparableLearner):
            return NotImplemented

        return (
            self.course,
            -self.score,
            self.name
        ) < (
            other.course,
            -other.score,
            other.name
        )

    def __repr__(self):

        return (
            f"{self.name} | "
            f"{self.course} | "
            f"{self.score}"
        )


comparable_learners = [

    ComparableLearner("Arun", "Python", 85),
    ComparableLearner("Bala", "Java", 90),
    ComparableLearner("Charan", "Python", 95),
    ComparableLearner("Deepak", "Java", 90),
    ComparableLearner("Ezhil", "Data Science", 88),
    ComparableLearner("Gokul", "Python", 85),
    ComparableLearner("Hari", "Data Science", 95)

]


print("\nSorting Using total_ordering:\n")

sorted_comparable = sorted(comparable_learners)

for learner in sorted_comparable:
    print(learner)


if __name__ == "__main__":
    pass
