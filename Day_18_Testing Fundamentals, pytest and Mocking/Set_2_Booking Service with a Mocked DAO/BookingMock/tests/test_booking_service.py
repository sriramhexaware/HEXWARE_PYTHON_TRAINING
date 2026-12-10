
from datetime import date, datetime, timedelta
from unittest.mock import Mock, MagicMock, patch

import pytest

from booking.booking_service import BookingService
from booking.exceptions import (
    SeatUnavailableError,
    PaymentFailedError,
    DatabaseError,
    InvalidBookingError
)


@pytest.fixture
def dao():
    return Mock()


@pytest.fixture
def gateway():
    return MagicMock()


@pytest.fixture
def service(dao, gateway):
    return BookingService(dao, gateway)


@pytest.fixture
def future_date():
    return date(2027, 1, 10)


def test_booking_success(service, dao, gateway, future_date):

    dao.check_seat_availability.return_value = True
    gateway.charge.return_value = True
    dao.create_booking.return_value = 101

    result = service.book_ticket(
        "U101", future_date, 2, 5000
    )

    assert result["status"] == "Success"
    assert result["booking_id"] == 101

    dao.check_seat_availability.assert_called_once_with(
        future_date, 2
    )
    gateway.charge.assert_called_once_with("U101", 5000)
    dao.create_booking.assert_called_once()
    gateway.refund.assert_not_called()


def test_seats_unavailable(service, dao, gateway, future_date):

    dao.check_seat_availability.return_value = False

    with pytest.raises(SeatUnavailableError):
        service.book_ticket("U101", future_date, 2, 5000)

    gateway.charge.assert_not_called()
    dao.create_booking.assert_not_called()


def test_payment_declined(service, dao, gateway, future_date):

    dao.check_seat_availability.return_value = True
    gateway.charge.return_value = False

    with pytest.raises(PaymentFailedError):
        service.book_ticket("U101", future_date, 2, 5000)

    dao.create_booking.assert_not_called()
    gateway.refund.assert_not_called()


def test_payment_gateway_failure(service, dao, gateway, future_date):

    dao.check_seat_availability.return_value = True
    gateway.charge.side_effect = RuntimeError("Gateway unavailable")

    with pytest.raises(PaymentFailedError):
        service.book_ticket("U101", future_date, 2, 5000)

    dao.create_booking.assert_not_called()


def test_database_availability_failure(
    service, dao, gateway, future_date
):

    dao.check_seat_availability.side_effect = RuntimeError(
        "Database unavailable"
    )

    with pytest.raises(DatabaseError):
        service.book_ticket("U101", future_date, 2, 5000)

    gateway.charge.assert_not_called()


def test_database_booking_failure_refunds_payment(
    service, dao, gateway, future_date
):

    dao.check_seat_availability.return_value = True
    gateway.charge.return_value = True
    dao.create_booking.side_effect = RuntimeError(
        "Database insert failed"
    )

    with pytest.raises(DatabaseError):
        service.book_ticket("U101", future_date, 2, 5000)

    gateway.refund.assert_called_once_with("U101", 5000)


@pytest.mark.parametrize(
    "available, requested, expected",
    [
        (True, 2, "Success"),
        (True, 5, "Success"),
        (False, 2, "Unavailable")
    ]
)
def test_parametrized_seat_availability(
    service, dao, gateway, future_date,
    available, requested, expected
):

    dao.check_seat_availability.return_value = available

    if available:
        gateway.charge.return_value = True
        dao.create_booking.return_value = 102

        result = service.book_ticket(
            "U101", future_date, requested, 5000
        )

        assert result["status"] == expected

    else:
        with pytest.raises(SeatUnavailableError):
            service.book_ticket(
                "U101", future_date, requested, 5000
            )

        gateway.charge.assert_not_called()
        dao.create_booking.assert_not_called()


@patch("booking.booking_service.datetime")
def test_booking_on_current_date(
    mock_datetime, service, dao, gateway
):

    mock_datetime.now.return_value = datetime(2027, 1, 10, 10, 0)

    booking_date = date(2027, 1, 10)

    dao.check_seat_availability.return_value = True
    gateway.charge.return_value = True
    dao.create_booking.return_value = 103

    result = service.book_ticket(
        "U101", booking_date, 2, 5000
    )

    assert result["status"] == "Success"


@patch("booking.booking_service.datetime")
def test_booking_on_past_date(
    mock_datetime, service, dao, gateway
):

    mock_datetime.now.return_value = datetime(2027, 1, 10, 10, 0)

    booking_date = date(2027, 1, 9)

    with pytest.raises(InvalidBookingError):
        service.book_ticket(
            "U101", booking_date, 2, 5000
        )

    dao.check_seat_availability.assert_not_called()
    gateway.charge.assert_not_called()
