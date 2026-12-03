def create_wrong_lambdas():
    discount_names = ["Early Bird", "Sibling", "Scholarship"]

    functions = []

    for name in discount_names:
        functions.append(lambda: name)

    return functions


def create_fixed_lambdas():
    discount_names = ["Early Bird", "Sibling", "Scholarship"]

    functions = []

    for name in discount_names:
        functions.append(lambda name=name: name)

    return functions