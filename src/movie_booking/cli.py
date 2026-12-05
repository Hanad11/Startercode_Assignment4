"""Command-line entry point for the Movie Ticket Booking System.

After installing the package this runs as either:
    movie-booking                  (console script from pyproject.toml)
    python -m movie_booking
"""

import argparse

from movie_booking import __version__
from movie_booking.booking_system import BookingSystem
from movie_booking.customer import Customer
from movie_booking.movie import Movie


def print_result(customer, tickets, result, movie):
    status = "OK  " if result["success"] else "FAIL"
    print(f"[{status}] {customer.name} (age {customer.age}) books {tickets} ticket(s): "
          f"{result['message']} -> seats left: {movie.available_seats}")


def run_demo():
    """Run a short demo that exercises every business rule."""
    system = BookingSystem()
    movie = Movie("Dune: Part Two", 20)
    print(f"Movie: {movie.title} | available seats: {movie.available_seats}")
    print("-" * 70)

    attempts = [
        (Customer("Alice", 25), 2),   # success, 18 seats left
        (Customer("Tim", 10), 1),     # rule 1: under 13
        (Customer("Bob", 30), 0),     # rule 2: quantity must be > 0
        (Customer("Carol", 45), 50),  # rule 3: more than available seats
        (Customer("Dan", 19), 18),    # success, movie is now sold out
        (Customer("Eve", 33), 1),     # rule 5: sold out
    ]
    for customer, tickets in attempts:
        result = system.book_ticket(customer, movie, tickets)
        print_result(customer, tickets, result, movie)
    return 0


def run_single_booking(args):
    """Book tickets once using the values given on the command line."""
    movie = Movie(args.title, args.seats)
    customer = Customer(args.name, args.age)
    result = BookingSystem().book_ticket(customer, movie, args.tickets)
    print(f"Movie: {movie.title} | available seats before booking: {args.seats}")
    print_result(customer, args.tickets, result, movie)
    return 0 if result["success"] else 1


def build_parser():
    parser = argparse.ArgumentParser(
        prog="movie-booking",
        description="Movie Ticket Booking System. Run with no arguments for a demo, "
                    "or pass --age and --tickets to make a single booking.")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    parser.add_argument("--title", default="Dune: Part Two", help="movie title")
    parser.add_argument("--seats", type=int, default=20, help="available seats for the movie")
    parser.add_argument("--name", default="Customer", help="customer name")
    parser.add_argument("--age", type=int, help="customer age")
    parser.add_argument("--tickets", type=int, help="number of tickets to book")
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    print(f"Movie Ticket Booking System v{__version__}")
    if args.age is None and args.tickets is None:
        return run_demo()
    if args.age is None or args.tickets is None:
        print("Please give both --age and --tickets (or neither to run the demo).")
        return 2
    return run_single_booking(args)


if __name__ == "__main__":
    raise SystemExit(main())
