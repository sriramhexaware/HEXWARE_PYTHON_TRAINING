

import heapq


class Learner:

    def __init__(
        self,
        learner_id: int,
        name: str,
        seniority: int,
        registration_time: int,
        course: str
    ):

        self.learner_id = learner_id
        self.name = name
        self.seniority = seniority
        self.registration_time = registration_time
        self.course = course

    def __repr__(self):
        return (
            f"ID: {self.learner_id} | "
            f"Name: {self.name} | "
            f"Seniority: {self.seniority} | "
            f"Course: {self.course}"
        )


class CourseWaitlist:

    def __init__(self):
        self.waitlist = []

    # Add learner to waitlist
    def add_learner(self, learner: Learner):

        priority = (
            -learner.seniority,
            learner.registration_time,
            learner
        )

        heapq.heappush(self.waitlist, priority)

        print(f"{learner.name} added to waitlist")

    # Promote next learner
    def promote_learner(self):

        if not self.waitlist:
            print("Waitlist is empty")
            return None

        priority = heapq.heappop(self.waitlist)

        learner = priority[2]

        print(f"Promoted: {learner.name}")

        return learner

    # Display waitlist in priority order
    def display_waitlist(self):

        print("\nWaitlist Priority Order:")

        for priority in sorted(self.waitlist):
            print(priority[2])


if __name__ == "__main__":

    waitlist = CourseWaitlist()

    learners = [
        Learner(101, "Arun", 5, 2, "Python"),
        Learner(102, "Bala", 3, 1, "Java"),
        Learner(103, "Charan", 5, 1, "Python"),
        Learner(104, "Deepak", 4, 3, "Java"),
        Learner(105, "Ezhil", 2, 4, "Python")
    ]

    for learner in learners:
        waitlist.add_learner(learner)

    waitlist.display_waitlist()

    print("\nPromoting Learners:")

    waitlist.promote_learner()
    waitlist.promote_learner()

    waitlist.display_waitlist()
