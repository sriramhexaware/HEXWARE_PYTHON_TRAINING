
from models.order import get_orders
from validations.rules import (
    valid_amount,
    valid_pincode,
    stock_available,
    coupon_valid,
    valid_payment
)
from utils.functional_utils import and_, or_, negate
from services.order_service import (
    calculate_order_values,
    find_order_by_id,
    find_order_result
)
from calculators.tax_calculator import get_tax_calculators


orders = get_orders()

# 1. Validation tests
assert valid_amount(orders[0]) is True
assert valid_pincode(orders[0]) is True
assert stock_available(orders[0]) is True
assert coupon_valid(orders[0]) is True
assert valid_payment(orders[0]) is True


# 2. Functional helper tests
validate_order = and_(
    valid_amount,
    valid_pincode,
    stock_available,
    coupon_valid,
    valid_payment
)

assert validate_order(orders[0]) is True
assert negate(valid_amount)(orders[2]) is True
assert or_(valid_amount, valid_payment)(orders[0]) is True


# 3. Filter test
valid_orders = list(filter(validate_order, orders))
assert len(valid_orders) == 5


# 4. Map and reduce tests
total, highest = calculate_order_values(valid_orders)

assert total == 14300
assert highest == 5000


# 5. None-handling tests
order = find_order_by_id(101, orders)

assert order is not None
assert order.order_id == 101

assert find_order_by_id(999, orders) is None


# 6. Result wrapper tests
result = find_order_result(101, orders)
assert result.success is True

result = find_order_result(999, orders)
assert result.success is False


# 7. Partial function tests
calculators = get_tax_calculators()

assert calculators["Tamil Nadu"](5000) == 250
assert calculators["Karnataka"](5000) == 400
assert calculators["Kerala"](5000) == 600


print("All Set 1 test cases passed!")
