
from dataclasses import dataclass
from typing import NamedTuple
import sys


# Frozen Dataclass
@dataclass(frozen=True)
class CustomerData:
    name: str
    email: str


# NamedTuple
class CustomerTuple(NamedTuple):
    name: str
    email: str


c1 = CustomerData("Sriram", "sriram@gmail.com")
c2 = CustomerTuple("Sriram", "sriram@gmail.com")

print("Frozen Dataclass:")
print(c1)

print("\nNamedTuple:")
print(c2)

# Compare equality
print("\nEquality:", c1 == c2)

# Memory comparison
print("\nMemory Usage:")
print("Dataclass:", sys.getsizeof(c1) + sys.getsizeof(c1.__dict__))
print("NamedTuple:", sys.getsizeof(c2))

# Try modifying values
try:
    c1.name = "Arun"
except Exception as e:
    print("\nDataclass:", type(e).__name__)

try:
    c2.name = "Arun"
except Exception as e:
    print("NamedTuple:", type(e).__name__)
