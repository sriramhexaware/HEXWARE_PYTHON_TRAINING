
class BookingError(Exception):
    pass


class SeatUnavailableError(BookingError):
    pass


class PaymentFailedError(BookingError):
    pass


class DatabaseError(BookingError):
    pass


class InvalidBookingError(BookingError):
    pass
