
from functools import partial


def calculate_tax(amount, rate):
    return amount * rate / 100


# Tamil Nadu - 5%
tamil_nadu_tax = partial(calculate_tax, rate=5)

# Karnataka - 8%
karnataka_tax = partial(calculate_tax, rate=8)

# Kerala - 12%
kerala_tax = partial(calculate_tax, rate=12)


def get_tax_calculators():

    return {
        "Tamil Nadu": tamil_nadu_tax,
        "Karnataka": karnataka_tax,
        "Kerala": kerala_tax
    }
