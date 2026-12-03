from services.order_service import calculate_order_values
from calculators.tax_calculator import get_tax_calculators
from datetime import date, timedelta

from models.order import get_orders
from services.order_service import find_order_by_id, find_order_result

# from models.order import Order

# from validations.rules import (
#     valid_amount,
#     valid_pincode,
#     stock_available,
#     coupon_valid,
#     valid_payment
# )


# order = Order(
#     101,
#     2500,
#     "641001",
#     2,
#     10,
#     date.today() + timedelta(days=5),
#     "UPI"
# )


# rules = [
#     valid_amount,
#     valid_pincode,
#     stock_available,
#     coupon_valid,
#     valid_payment
# ]


# for rule in rules:
#     print(rule.__name__, ":", rule(order))


from models.order import get_orders

from validations.rules import (
    valid_amount,
    valid_pincode,
    stock_available,
    coupon_valid,
    valid_payment
)

from utils.functional_utils import and_, or_, negate


orders = get_orders()

# Combine all five validation rules
validate_order = and_(
    valid_amount,
    valid_pincode,
    stock_available,
    coupon_valid,
    valid_payment
)

# Filter valid orders
valid_orders = list(filter(validate_order, orders))

print("Valid Orders:")

for order in valid_orders:
    print(order.order_id, order.amount)


print("\nValid Order Count:", len(valid_orders))


# Demonstrate OR helper
payment_or_amount = or_(valid_amount, valid_payment)

print("\nOR Result:", payment_or_amount(orders[0]))


# Demonstrate negate helper
invalid_amount = negate(valid_amount)

print("Negate Result:", invalid_amount(orders[0]))

total, highest = calculate_order_values(valid_orders)

print("\nOrder Summary")
print("Total Payable:", total)
print("Highest Order Value:", highest)

print("\nState-wise Tax Calculation")

tax_calculators = get_tax_calculators()

amount = 5000

for state, calculator in tax_calculators.items():

    tax = calculator(amount)

    print(state, "Tax:", tax)


orders = get_orders()

# Guard clause
order = find_order_by_id(101, orders)

if order is None:
    print("Order not found")
else:
    print("Order Amount:", order.amount)


# Walrus operator
if (order := find_order_by_id(102, orders)) is not None:
    print("Order Found:", order.order_id)
    print("Amount:", order.amount)
else:
    print("Order Not Found")


# Result-style wrapper
result = find_order_result(999, orders)

if result.success:
    print(result.data.order_id)
else:
    print(result.message)

