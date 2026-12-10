from discount.exceptions import InvalidDiscountError


class DiscountService:

    MAX_DISCOUNT = 25

    def calculate_discount(
        self,
        price,
        coupon_discount,
        loyalty_discount
    ):

        if price <= 0:
            raise ValueError("Price must be positive")

        if coupon_discount < 0 or loyalty_discount < 0:
            raise InvalidDiscountError(
                "Discount cannot be negative"
            )

        total_discount = coupon_discount + loyalty_discount

        if total_discount > self.MAX_DISCOUNT:
            total_discount = self.MAX_DISCOUNT

        discount_amount = price * total_discount / 100

        return price - discount_amount