class DiscountRule:

    def __init__(self, discount_type, percentage):
        self.discount_type = discount_type
        self.percentage = percentage

    def __call__(self, amount):
        discounted_amount = amount - (amount * self.percentage / 100)

        print(
            self.discount_type,
            self.percentage,
            "% Discount:",
            amount,
            "->",
            discounted_amount
        )

        return discounted_amount


early_bird = DiscountRule("Early Bird", 10)
sibling_discount = DiscountRule("Sibling", 5)
scholarship_discount = DiscountRule("Scholarship", 15)