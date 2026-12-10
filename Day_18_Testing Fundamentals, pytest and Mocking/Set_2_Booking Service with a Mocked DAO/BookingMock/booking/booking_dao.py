
class BookingDAO:

    def check_seat_availability(self, booking_date, seats):
        raise NotImplementedError

    def create_booking(self, booking_details):
        raise NotImplementedError
