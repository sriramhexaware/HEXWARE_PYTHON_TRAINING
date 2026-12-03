from models.student import Student


# Bound method example
def get_student_names(students):

    return list(map(Student.display_name, students))


# Constructor reference example
def create_students(student_data):

    return list(map(lambda data: Student(*data), student_data))


# Dictionary dispatch example
def get_operations():

    return {
        "name": Student.display_name,
        "fee": Student.get_fee
    }


# Sorting using bound method
def sort_students(students):

    return sorted(students, key=Student.get_fee)