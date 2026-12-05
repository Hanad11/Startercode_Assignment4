"""Application Driver Layer for the Movie Ticket Booking System.

The acceptance tests describe WHAT the business wants (Given/When/Then).
This driver knows HOW to make the application do it: which classes to
create, which method to call and how to read the result.

Acceptance tests -> BookingDriver -> BookingSystem / Movie / Customer

The step definitions never import the application classes directly. If
the system is later reached through a web API, a database or the CLI,
only this file has to change; the scenarios stay exactly the same.
"""

from movie_booking.booking_system import BookingSystem
from movie_booking.customer import Customer
from movie_booking.movie import Movie


class BookingDriver:
    def __init__(self, system=None):
        self.system = system or BookingSystem()
        self.movie = None
        self.customer = None
        self.result = None

    # ---------- Given: set up the situation ----------
    def create_movie(self, title, seats):
        self.movie = Movie(title, seats)
        return self.movie

    def create_customer(self, name, age):
        self.customer = Customer(name, age)
        return self.customer

    # ---------- When: perform the business action ----------
    def book_tickets(self, count):
        if self.movie is None or self.customer is None:
            raise RuntimeError("Create a movie and a customer before booking tickets")
        self.result = self.system.book_ticket(self.customer, self.movie, count)
        return self.result

    # ---------- Then: read the outcome in business terms ----------
    def booking_succeeded(self):
        return self.result is not None and self.result["success"]

    def booking_message(self):
        return None if self.result is None else self.result["message"]

    def tickets_booked(self):
        if self.booking_succeeded():
            return self.result["tickets"]
        return 0

    def available_seats(self):
        return self.movie.available_seats
