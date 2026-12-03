from models.student import Student
from utils.callable_utils import (
    get_student_names,
    create_students,
    get_operations,
    sort_students
)
from utils.closure_examples import (
    create_wrong_lambdas,
    create_fixed_lambdas
)


students = [
    Student(101, "Arun", 50000, 1, True),
    Student(102, "Bala", 30000, 0, False),
    Student(103, "Charan", 60000, 2, True)
]


if __name__ == "__main__":

    print("Student Names:")
    print(get_student_names(students))

    print("\nCreated Students:")

    student_data = [
        (104, "David", 40000, 0, False),
        (105, "Ezhil", 35000, 1, True)
    ]

    new_students = create_students(student_data)

    for student in new_students:
        print(student.display_name())

    print("\nDictionary Dispatch:")

    operations = get_operations()

    print(operations["name"](students[0]))
    print(operations["fee"](students[0]))

    print("\nSorted Students:")

    sorted_students = sort_students(students)

    for student in sorted_students:
        print(student.name, student.fee)

    print("\nClosure Late Binding:")

    wrong_functions = create_wrong_lambdas()
    print([function() for function in wrong_functions])

    print("\nClosure Fixed:")

    fixed_functions = create_fixed_lambdas()
    print([function() for function in fixed_functions])