
from datetime import date


def valid_amount(order):
    return order.amount > 0


def valid_pincode(order):
    pincode = str(order.pincode)
    return pincode.isdigit() and len(pincode) == 6


def stock_available(order):
    return order.quantity <= order.stock


def coupon_valid(order):
    return order.coupon_expiry >= date.today()


def valid_payment(order):
    allowed_modes = {"UPI", "CARD", "COD", "NETBANKING"}
    return order.payment_mode in allowed_modes
