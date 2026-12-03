
from functools import reduce
from models.order import Order
from models.result import Result

def calculate_order_values(orders):

    # Extract order amounts
    amounts = list(map(lambda order: order.amount, orders))

    # Calculate total payable
    total = reduce(lambda a, b: a + b, amounts, 0)

    # Find highest order value
    highest = reduce(lambda a, b: max(a, b), amounts, 0)

    return total, highest

def find_order_by_id(order_id, orders) -> Order | None:

    for order in orders:

        if order.order_id == order_id:
            return order

    return None


def find_order_result(order_id, orders):

    order = find_order_by_id(order_id, orders)

    if order is None:
        return Result(False, message="Order not found")

    return Result(True, data=order, message="Order found")


