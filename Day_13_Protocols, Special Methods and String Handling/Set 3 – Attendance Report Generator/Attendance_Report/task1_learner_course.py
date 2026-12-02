
class Learner:

    def __init__(self, learner_id, name):
        self.learner_id = learner_id
        self.name = name

    def __eq__(self, other):
        return self.learner_id == other.learner_id

    def __hash__(self):
        return hash(self.learner_id)


class Course:

    def __init__(self, course_id, course_name):
        self.course_id = course_id
        self.course_name = course_name

    def __eq__(self, other):
        return self.course_id == other.course_id

    def __hash__(self):
        return hash(self.course_id)


# Creating objects
l1 = Learner("L101", "Asha")
l2 = Learner("L101", "Asha Kumar")

c1 = Course("C101", "Python")
c2 = Course("C101", "Python Programming")


# Using objects as dictionary keys
attendance = {
    l1: 90,
    c1: 85
}

print("Learner Lookup:", attendance[l2])
print("Course Lookup:", attendance[c2])

print("Dictionary Size:", len(attendance))
