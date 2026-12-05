"""Automated acceptance tests (pytest-bdd).

The scenarios live in features/movie_booking.feature and are written in
Given/When/Then form. Each step below only talks to the Application
Driver (BookingDriver); none of them touch BookingSystem, Movie or
Customer directly.
"""

import pytest
from pytest_bdd import given, parsers, scenarios, then, when

from drivers.booking_driver import BookingDriver

# Turn every scenario in the feature file into a pytest test
scenarios("features/movie_booking.feature")


@pytest.fixture
def driver():
    """A fresh driver (and so a fresh booking system) for every scenario."""
    return BookingDriver()


# ---------- Given ----------

@given(parsers.parse('a movie "{title}" has {seats:d} available seats'))
def movie_with_available_seats(driver, title, seats):
    driver.create_movie(title, seats)


@given(parsers.parse("a customer is {age:d} years old"))
def customer_with_age(driver, age):
    driver.create_customer("Test Customer", age)


@given(parsers.re(r"the customer has already booked (?P<quantity>\d+) tickets?"),
       converters={"quantity": int})
def customer_already_booked(driver, quantity):
    driver.book_tickets(quantity)
    assert driver.booking_succeeded(), driver.booking_message()


# ---------- When ----------

@when(parsers.re(r"the customer books (?P<quantity>-?\d+) tickets?"),
      converters={"quantity": int})
def customer_books_tickets(driver, quantity):
    driver.book_tickets(quantity)


# ---------- Then ----------

@then("the booking is successful")
def booking_is_successful(driver):
    assert driver.booking_succeeded(), driver.booking_message()


@then(parsers.parse('the booking is rejected with the message "{message}"'))
def booking_is_rejected(driver, message):
    assert not driver.booking_succeeded()
    assert driver.booking_message() == message


@then(parsers.re(r"(?P<seats>\d+) seats? remains? available"),
      converters={"seats": int})
def seats_remain_available(driver, seats):
    assert driver.available_seats() == seats
