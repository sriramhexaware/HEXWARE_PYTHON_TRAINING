
from datetime import datetime

from booking.exceptions import (
    BookingError,
    SeatUnavailableError,
    PaymentFailedError,
    DatabaseError,
    InvalidBookingError
)


class BookingService:

    def __init__(self, booking_dao, payment_gateway):
        self.booking_dao = booking_dao
        self.payment_gateway = payment_gateway

    def book_ticket(self, user_id, booking_date, seats, amount):

        if seats <= 0 or seats > 6:
            raise InvalidBookingError("Seats must be between 1 and 6")

        if amount <= 0:
            raise InvalidBookingError("Amount must be positive")

        if booking_date < datetime.now().date():
            raise InvalidBookingError("Cannot book for a past date")

        try:
            available = self.booking_dao.check_seat_availability(
                booking_date, seats
            )
        except Exception as error:
            raise DatabaseError("Unable to check seat availability") from error

        if not available:
            raise SeatUnavailableError("Seats are not available")

        try:
            payment_success = self.payment_gateway.charge(user_id, amount)
        except Exception as error:
            raise PaymentFailedError("Payment processing failed") from error

        if not payment_success:
            raise PaymentFailedError("Payment declined")

        booking_details = {
            "user_id": user_id,
            "booking_date": booking_date,
            "seats": seats,
            "amount": amount
        }

        try:
            booking_id = self.booking_dao.create_booking(booking_details)

        except Exception as error:
            try:
                self.payment_gateway.refund(user_id, amount)
            except Exception as refund_error:
                raise BookingError(
                    "Booking failed and refund could not be processed"
                ) from refund_error

            raise DatabaseError("Booking failed. Payment refunded.") from error

        return {
            "status": "Success",
            "booking_id": booking_id,
            "message": "Booking confirmed"
        }
