
from datetime import date


class Order:

    def __init__(
        self,
        order_id,
        amount,
        pincode,
        quantity,
        stock,
        coupon_expiry,
        payment_mode
    ):
        self.order_id = order_id
        self.amount = amount
        self.pincode = pincode
        self.quantity = quantity
        self.stock = stock
        self.coupon_expiry = coupon_expiry
        self.payment_mode = payment_mode


from datetime import date, timedelta


def get_orders():

    return [
        Order(101, 2500, "641001", 2, 10, date.today() + timedelta(days=5), "UPI"),
        Order(102, 1500, "641002", 1, 5, date.today() + timedelta(days=3), "CARD"),
        Order(103, -500, "641003", 1, 5, date.today() + timedelta(days=5), "UPI"),
        Order(104, 3000, "641004", 10, 5, date.today() + timedelta(days=5), "COD"),
        Order(105, 1200, "12345", 1, 5, date.today() + timedelta(days=5), "CARD"),
        Order(106, 4500, "641006", 2, 10, date.today() - timedelta(days=2), "UPI"),
        Order(107, 2000, "641007", 1, 5, date.today() + timedelta(days=5), "CHEQUE"),
        Order(108, 3500, "641008", 3, 10, date.today() + timedelta(days=2), "UPI"),
        Order(109, 1800, "641009", 1, 5, date.today() + timedelta(days=5), "CARD"),
        Order(110, 5000, "641010", 2, 10, date.today() + timedelta(days=5), "COD")
    ]


