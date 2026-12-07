"""Task 1: Complete.

Small cleaning functions for customer and payment data.

Each function has its name, arguments and docstring, but no code yet.
Put your cursor at the end of a docstring, press Enter, and let Copilot
suggest the body. Tab accepts a suggestion; Esc rejects it.

Then run the tests from the terminal:

    pytest copilot/test_transforms.py

A passing test doesn't prove the code is right: read every line you accept.
"""

from datetime import datetime
from decimal import Decimal


def full_name(first_name, last_name):
    """Join a first and last name in title case.

    Pagila stores names in capitals: full_name("MARY", "SMITH") returns "Mary Smith".
    Extra spaces around either part are removed.

    """
    return f"{first_name.strip().title()} {last_name.strip().title()}"


def clean_email(email):
    """Return the email address stripped of spaces and in lower case.

    Return None if the value is None, blank, or has no "@" in it.
    clean_email("  Mary.Smith@SakilaCustomer.org ") returns "mary.smith@sakilacustomer.org".
    """

    return email.strip().lower() if email and "@" in email else None


def parse_amount(text):
    """Turn a money string such as "£1,234.50" into Decimal("1234.50").

    Remove the pound sign, commas and spaces before converting.
    Return None if the value is None or blank.
    """

    return Decimal(text.replace("£", "").replace(",", "").strip()) if text else None


def rental_days(rental_date, return_date):
    """Whole days between two "YYYY-MM-DD HH:MM:SS" strings.

    Return None if return_date is None or blank (the film hasn't come back yet).
    rental_days("2022-08-01 10:00:00", "2022-08-04 09:00:00") returns 2,
    because 2 days and 23 hours is 2 whole days.
    """
    if not return_date:
        return None
    rented = datetime.fromisoformat(rental_date)
    returned = datetime.fromisoformat(return_date)
    return (returned - rented).days
