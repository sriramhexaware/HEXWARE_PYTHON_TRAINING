
# Attendance details
learners = [
    ("L101", "Asha", 90, 100),
    ("L102", "Ravi", 85, 100),
    ("L103", "Kumar", 75, 100),
    ("L104", "Priya", 95, 100)
]


# Report title
print("ATTENDANCE REPORT".center(55, "="))

print()

# Table heading
print(
    "ID".ljust(12),
    "Name".ljust(15),
    "Present".rjust(10),
    "Percentage".rjust(12)
)

print("-" * 55)


# Generate report
for learner_id, name, present, total in learners:

    percentage = (present / total) * 100

    print(
        learner_id.ljust(12),
        name.ljust(15),
        str(present).rjust(10),
        "{:.2f}%".format(percentage).rjust(12)
    )


print("-" * 55)
