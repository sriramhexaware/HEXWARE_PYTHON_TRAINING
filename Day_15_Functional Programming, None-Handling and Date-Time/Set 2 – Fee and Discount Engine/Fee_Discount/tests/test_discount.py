from models.student import Student

from services.fee_service import calculate_fee

from services.student_service import (
    get_eligible_students,
    get_eligible_students_functional,
    get_eligible_students_comprehension
)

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
    Student(102, "Bala", 40000, 0, False),
    Student(103, "Charan", 60000, 2, True),
    Student(104, "David", 25000, 0, True),
    Student(105, "Ezhil", 35000, 1, True)
]


# Discount tests
assert calculate_fee(students[0]) == 36337.5
assert calculate_fee(students[1]) == 36000


# Procedural, functional and comprehension tests
expected_names = ["Arun", "Charan", "Ezhil"]

assert get_eligible_students(students) == expected_names
assert get_eligible_students_functional(students) == expected_names
assert get_eligible_students_comprehension(students) == expected_names


# Bound method tests
assert get_student_names(students) == [
    "Arun", "Bala", "Charan", "David", "Ezhil"
]

assert sort_students(students)[0].name == "David"


# Constructor reference test
student_data = [
    (106, "Frank", 45000, 0, False)
]

created_students = create_students(student_data)

assert created_students[0].name == "Frank"


# Dictionary dispatch test
operations = get_operations()

assert operations["name"](students[0]) == "Arun"
assert operations["fee"](students[0]) == 50000


# Closure tests
wrong_functions = create_wrong_lambdas()
fixed_functions = create_fixed_lambdas()

assert [function() for function in wrong_functions] == [
    "Scholarship",
    "Scholarship",
    "Scholarship"
]

assert [function() for function in fixed_functions] == [
    "Early Bird",
    "Sibling",
    "Scholarship"
]


print("All Set 2 tests passed!")