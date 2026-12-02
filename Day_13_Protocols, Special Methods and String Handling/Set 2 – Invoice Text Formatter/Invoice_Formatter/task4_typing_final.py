
from typing import Final


# Constant
TAX_RATE: Final[float] = 0.18

subtotal = 50000

tax = subtotal * TAX_RATE
total = subtotal + tax

print("Subtotal:", subtotal)
print("Tax Rate:", TAX_RATE)
print("Tax Amount:", tax)
print("Grand Total:", total)


# Reassigning Final variable
TAX_RATE = 0.10

print("\nUpdated Tax Rate:", TAX_RATE)
