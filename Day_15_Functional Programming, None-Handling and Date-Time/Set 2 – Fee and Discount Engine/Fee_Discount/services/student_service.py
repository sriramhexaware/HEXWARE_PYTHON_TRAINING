def get_eligible_students(students):

    eligible = []

    for student in students:

        if student.fee >= 30000 and student.scholarship:

            eligible.append(student.name)

    return eligible

def get_eligible_students_functional(students):

    return list(
        map(
            lambda student: student.name,
            filter(
                lambda student: student.fee >= 30000 and student.scholarship,
                students
            )
        )
    )

def get_eligible_students_comprehension(students):

    return [
        student.name
        for student in students
        if student.fee >= 30000 and student.scholarship
    ]