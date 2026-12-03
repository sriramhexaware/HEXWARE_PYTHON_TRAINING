from functools import reduce

from rules.discount_rule import (
    early_bird,
    sibling_discount,
    scholarship_discount
)


def calculate_fee(student):

    rules = [early_bird]

    if student.siblings > 0:
        rules.append(sibling_discount)

    if student.scholarship:
        rules.append(scholarship_discount)

    final_fee = reduce(
        lambda amount, rule: rule(amount),
        rules,
        student.fee
    )

    return final_fee