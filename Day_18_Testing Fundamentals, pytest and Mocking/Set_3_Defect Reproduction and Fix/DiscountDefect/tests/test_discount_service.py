
import pytest

from discount.discount_service import DiscountService
from discount.exceptions import InvalidDiscountError


test_state = {"count": 0}


@pytest.fixture(autouse=True)
def reset_test_state():
    test_state["count"] = 0
    yield
    test_state["count"] = 0


@pytest.fixture
def discount_service():
    return DiscountService()


@pytest.mark.parametrize(
    "price, coupon, loyalty, expected",
    [
        (1000, 10, 5, 850),
        (1000, 20, 5, 750),
        (1000, 20, 10, 750),
        (2000, 10, 10, 1600),
        (500, 0, 0, 500)
    ]
)
def test_discount_calculation(
    discount_service, price, coupon, loyalty, expected
):
    test_state["count"] += 1

    result = discount_service.calculate_discount(
        price, coupon, loyalty
    )

    assert result == expected
    assert test_state["count"] == 1


@pytest.mark.parametrize(
    "price, coupon, loyalty",
    [
        (0, 10, 5),
        (-100, 10, 5)
    ]
)
def test_invalid_price(
    discount_service, price, coupon, loyalty
):
    with pytest.raises(ValueError):
        discount_service.calculate_discount(
            price, coupon, loyalty
        )


@pytest.mark.parametrize(
    "coupon, loyalty",
    [
        (-5, 10),
        (10, -5),
        (-5, -10)
    ]
)
def test_negative_discount(discount_service, coupon, loyalty):
    with pytest.raises(InvalidDiscountError):
        discount_service.calculate_discount(
            1000, coupon, loyalty
        )
