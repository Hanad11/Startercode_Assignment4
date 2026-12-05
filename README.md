# Movie Ticket Booking System

CSCN73010 Software Quality III: Build and Release - Assignment 4
Author: Liban Nur (8943209)

A small Python application that books movie tickets, packaged as a
distributable Python package (source distribution + wheel) and verified
with automated Given/When/Then acceptance tests that run through an
Application Driver Layer.

## Business rules

1. Customers must be at least 13 years old to book tickets.
2. Ticket quantity must be greater than zero.
3. Customers cannot book more tickets than available seats.
4. Successful bookings reduce the available seat count.
5. Sold-out movies cannot accept additional bookings.

## Project layout

```
pyproject.toml                  packaging configuration (PEP 517 / PEP 621)
MANIFEST.in                     extra files for the source distribution
src/movie_booking/              the application package
    movie.py  customer.py  booking_system.py
    cli.py  __main__.py         command-line entry point (movie-booking)
drivers/booking_driver.py       Application Driver Layer
tests/acceptance/features/      Given/When/Then scenarios (.feature)
tests/acceptance/test_movie_booking_acceptance.py   step definitions (pytest-bdd)
tests/unit/test_booking.py      unit tests
dist/                           built .tar.gz and .whl
docs/                           screenshots and architecture diagram
```

## Task 1 - Packaging commands (Windows, cmd)

```bat
:: 1. Install the build front-end
python -m pip install --upgrade build

:: 2. Build both distributions (sdist + wheel) into dist\
python -m build
dir dist
::    movie_booking_system-1.0.0.tar.gz
::    movie_booking_system-1.0.0-py3-none-any.whl

:: 3. Create a clean virtual environment and install the wheel
python -m venv clean_env
clean_env\Scripts\activate
python -m pip list
pip install dist\movie_booking_system-1.0.0-py3-none-any.whl

:: 4. Run the installed application (from any folder)
cd %USERPROFILE%
movie-booking --version
movie-booking
movie-booking --name Alice --age 25 --seats 20 --tickets 2
python -m movie_booking --name Tim --age 10 --tickets 1

:: 5. (Optional) the source distribution installs the same way
pip install dist\movie_booking_system-1.0.0.tar.gz
```

On Linux/macOS use `source clean_env/bin/activate` instead of
`clean_env\Scripts\activate`.

## Task 2 - Running the tests

```bat
python -m venv dev_env
dev_env\Scripts\activate
pip install -e ".[test]"

pytest -v                                    :: all unit + acceptance tests
pytest tests/acceptance -v                   :: acceptance tests only
pytest tests/acceptance --gherkin-terminal-reporter -vv   :: show Given/When/Then steps
```

## Architecture

```
features/movie_booking.feature      (WHAT - business language, Given/When/Then)
            |
test_movie_booking_acceptance.py    (step definitions - glue code)
            |
drivers/booking_driver.py           (HOW - Application Driver Layer)
            |
movie_booking package               (system under test: BookingSystem, Movie, Customer)
```

See `docs/architecture.png` for the diagram.
