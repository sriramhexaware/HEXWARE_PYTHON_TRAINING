
def and_(*rules):

    def combined(order):
        return all(rule(order) for rule in rules)

    return combined


def or_(*rules):

    def combined(order):
        return any(rule(order) for rule in rules)

    return combined


def negate(rule):

    def combined(order):
        return not rule(order)

    return combined
