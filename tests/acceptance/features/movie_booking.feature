Feature: Movie ticket booking
  As a cinema customer
  I want to book tickets for a movie
  So that I have a seat for the showing

  Business rules:
    1. Customers must be at least 13 years old to book tickets.
    2. Ticket quantity must be greater than zero.
    3. Customers cannot book more tickets than available seats.
    4. Successful bookings reduce the available seat count.
    5. Sold-out movies cannot accept additional bookings.

  # ---------- Successful scenarios ----------

  Scenario: Adult customer books tickets successfully
    Given a movie "Dune: Part Two" has 20 available seats
    And a customer is 25 years old
    When the customer books 2 tickets
    Then the booking is successful
    And 18 seats remain available

  Scenario: Customer who is exactly 13 years old can book
    Given a movie "Inside Out 2" has 10 available seats
    And a customer is 13 years old
    When the customer books 1 ticket
    Then the booking is successful
    And 9 seats remain available

  Scenario: Booking all remaining seats leaves the movie sold out
    Given a movie "Oppenheimer" has 4 available seats
    And a customer is 30 years old
    When the customer books 4 tickets
    Then the booking is successful
    And 0 seats remain available

  # ---------- Failure scenarios ----------

  Scenario: Customer under 13 cannot book tickets
    Given a movie "The Batman" has 20 available seats
    And a customer is 12 years old
    When the customer books 1 ticket
    Then the booking is rejected with the message "Customer does not meet age requirement"
    And 20 seats remain available

  Scenario Outline: Ticket quantity must be greater than zero
    Given a movie "Wicked" has 20 available seats
    And a customer is 25 years old
    When the customer books <quantity> tickets
    Then the booking is rejected with the message "Invalid ticket quantity"
    And 20 seats remain available

    Examples:
      | quantity |
      | 0        |
      | -3       |

  Scenario: Customer cannot book more tickets than the available seats
    Given a movie "Gladiator II" has 3 available seats
    And a customer is 40 years old
    When the customer books 5 tickets
    Then the booking is rejected with the message "Not enough seats available"
    And 3 seats remain available

  Scenario: Sold-out movie does not accept a booking
    Given a movie "Barbie" has 0 available seats
    And a customer is 22 years old
    When the customer books 1 ticket
    Then the booking is rejected with the message "Movie sold out"
    And 0 seats remain available

  Scenario: Movie that sold out after an earlier booking rejects new bookings
    Given a movie "Interstellar" has 2 available seats
    And a customer is 28 years old
    And the customer has already booked 2 tickets
    When the customer books 1 ticket
    Then the booking is rejected with the message "Movie sold out"
    And 0 seats remain available
