
class Learner:

    def __init__(self, learner_id, name, course):
        self.learner_id = learner_id
        self.name = name
        self.course = course

    # Static method
    @staticmethod
    def validate_id(learner_id):
        return learner_id.startswith("L") and learner_id[1:].isdigit()

    # Class method
    @classmethod
    def from_dict(cls, data):
        return cls(
            data["learner_id"],
            data["name"],
            data["course"]
        )

    def display(self):
        print("Learner ID:", self.learner_id)
        print("Name:", self.name)
        print("Course:", self.course)


# Learner details
data = {
    "learner_id": "L101",
    "name": "Asha",
    "course": "Python"
}


# Validate ID
print("Valid ID:", Learner.validate_id(data["learner_id"]))

# Create object from dictionary
learner = Learner.from_dict(data)

# Display details
print()
learner.display()

# Invalid ID validation
print("\nInvalid ID:", Learner.validate_id("ABC101"))
