"""Number validation utilities."""

from math import isqrt


def is_prime(n: int) -> bool:
    """Check if a number is prime.

    Args:
        n: Integer to check.

    Returns:
        True if n is prime, False otherwise.
    """
    if n < 2:
        return False
    if n < 4:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True


def is_even(n: int) -> bool:
    """Check if a number is even."""
    return n % 2 == 0


def is_positive(n: float) -> bool:
    """Check if a number is positive (greater than zero)."""
    return n > 0


def is_in_range(n: float, low: float, high: float) -> bool:
    """Check if a number is within a given range (inclusive).

    Raises:
        ValueError: If low is greater than high.
    """
    if low > high:
        raise ValueError("low must be less than or equal to high")
    return low <= n <= high


def is_perfect_square(n: int) -> bool:
    """Check if a non-negative integer is a perfect square.

    Raises:
        ValueError: If n is negative.
    """
    if n < 0:
        raise ValueError("n must be non-negative")
    root = isqrt(n)
    return root * root == n
