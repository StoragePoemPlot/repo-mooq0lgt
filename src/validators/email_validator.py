"""Email validation utilities."""

import re

EMAIL_PATTERN = re.compile(r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$")


def is_valid_email(email: str) -> bool:
    """Check if a string is a valid email address format."""
    if not email:
        return False
    return bool(EMAIL_PATTERN.match(email))


def extract_domain(email: str) -> str:
    """Extract the domain part from an email address.

    Raises:
        ValueError: If the email is not valid.
    """
    if not is_valid_email(email):
        raise ValueError(f"Invalid email address: {email}")
    return email.split("@")[1]


def extract_username(email: str) -> str:
    """Extract the username part from an email address.

    Raises:
        ValueError: If the email is not valid.
    """
    if not is_valid_email(email):
        raise ValueError(f"Invalid email address: {email}")
    return email.split("@")[0]
