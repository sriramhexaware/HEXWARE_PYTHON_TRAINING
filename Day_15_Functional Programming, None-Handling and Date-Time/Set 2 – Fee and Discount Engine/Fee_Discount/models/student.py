class Student:

    def __init__(self, student_id, name, fee, siblings, scholarship):
        self.student_id = student_id
        self.name = name
        self.fee = fee
        self.siblings = siblings
        self.scholarship = scholarship

    def display_name(self):
        return self.name

    def get_fee(self):
        return self.fee