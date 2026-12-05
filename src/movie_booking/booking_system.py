MINIMUM_AGE = 13


class BookingSystem:
    """Applies the business rules for booking movie tickets.

    Business rules:
      1. Customers must be at least 13 years old to book tickets.
      2. Ticket quantity must be greater than zero.
      3. Customers cannot book more tickets than available seats.
      4. Successful bookings reduce the available seat count.
      5. Sold-out movies cannot accept additional bookings.
    """

    def book_ticket(self, customer, movie, tickets):
        if customer.age < MINIMUM_AGE:  # Rule 1
            return {'success': False, 'message': 'Customer does not meet age requirement'}
        if tickets <= 0:  # Rule 2
            return {'success': False, 'message': 'Invalid ticket quantity'}
        if movie.available_seats == 0:  # Rule 5
            return {'success': False, 'message': 'Movie sold out'}
        if movie.available_seats < tickets:  # Rule 3
            return {'success': False, 'message': 'Not enough seats available'}
        movie.available_seats -= tickets  # Rule 4
        return {'success': True, 'message': 'Booking successful', 'tickets': tickets}
