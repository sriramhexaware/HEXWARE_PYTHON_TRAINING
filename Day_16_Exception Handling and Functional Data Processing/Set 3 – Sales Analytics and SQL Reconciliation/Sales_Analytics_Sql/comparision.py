sales = [
    {"order_id": 101, "price": 50000, "quantity": 1},
    {"order_id": 102, "price": 1000, "quantity": 2},
    {"order_id": 103, "price": 500, "quantity": 2},
    {"order_id": 104, "price": 2000, "quantity": 3},
    {"order_id": 105, "price": 2500, "quantity": 1}
]


# Using list comprehension
high_value_orders = [
    order["order_id"]
    for order in sales
    if order["price"] * order["quantity"] >= 10000
]

print("Using comprehension:", high_value_orders)


# Using normal loop
high_value_orders = []

for order in sales:
    total = order["price"] * order["quantity"]

    if total >= 10000:
        print(f"Checking order {order['order_id']}")

        high_value_orders.append(order["order_id"])

print("Using loop:", high_value_orders)