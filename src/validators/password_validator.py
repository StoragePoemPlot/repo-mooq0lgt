"""Password validation utilities."""

import re


def has_minimum_length(password: str, min_length: int = 8) -> bool:
    """Check if a password meets the minimum length requirement."""
    return len(password) >= min_length


def is_strong_password(password: str) -> bool:
    """Check if a password is strong.

    A strong password must:
    - Be at least 8 characters long
    - Contain at least one uppercase letter
    - Contain at least one lowercase letter
    - Contain at least one digit
    - Contain at least one special character (!@#$%^&*()_+-=[]{}|;:,.<>?)
    """
    if len(password) < 8:
        return False
    if not re.search(r"[A-Z]", password):
        return False
    if not re.search(r"[a-z]", password):
        return False
    if not re.search(r"\d", password):
        return False
    if not re.search(r"[!@#$%^&*()\-_+=\[\]{}|;:,.<>?]", password):
        return False
    return True


def get_password_strength(password: str) -> str:
    """Rate the strength of a password.

    Returns:
        One of: 'weak', 'fair', 'good', 'strong', 'very_strong'
    """
    score = 0

    if len(password) >= 8:
        score += 1
    if len(password) >= 12:
        score += 1
    if re.search(r"[A-Z]", password):
        score += 1
    if re.search(r"[a-z]", password):
        score += 1
    if re.search(r"\d", password):
        score += 1
    if re.search(r"[!@#$%^&*()\-_+=\[\]{}|;:,.<>?]", password):
        score += 1
    if len(password) >= 16:
        score += 1

    if score <= 2:
        return "weak"
    elif score <= 3:
        return "fair"
    elif score <= 4:
        return "good"
    elif score <= 5:
        return "strong"
    else:
        return "very_strong"
