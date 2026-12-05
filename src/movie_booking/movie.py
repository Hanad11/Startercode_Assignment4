class Movie:
    """A movie showing with a number of seats that can still be booked."""

    def __init__(self, title, seats):
        self.title = title
        self.available_seats = seats
