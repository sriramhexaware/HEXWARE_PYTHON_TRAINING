
from dataclasses import dataclass


@dataclass(frozen=True)
class AttendanceRecord:

    learner_id: str
    name: str
    date: str
    status: str


# Creating object
record = AttendanceRecord(
    "L101",
    "Asha",
    "2024-03-01",
    "P"
)

# Display record
print("Attendance Record:")
print(record)

# Access attributes
print("\nLearner:", record.name)
print("Status:", record.status)

# Try modifying attribute
try:
    record.status = "A"

except Exception as e:
    print("\nError:", type(e).__name__)
    print(e)
