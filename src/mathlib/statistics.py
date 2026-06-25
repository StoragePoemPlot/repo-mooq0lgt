"""Statistical functions."""

from __future__ import annotations

from collections import Counter
from math import sqrt


def mean(numbers: list[float]) -> float:
    """Calculate the arithmetic mean of a list of numbers.

    Raises:
        ValueError: If the list is empty.
    """
    if not numbers:
        raise ValueError("Cannot calculate mean of an empty list")
    return sum(numbers) / len(numbers)


def median(numbers: list[float]) -> float:
    """Calculate the median of a list of numbers.

    Raises:
        ValueError: If the list is empty.
    """
    if not numbers:
        raise ValueError("Cannot calculate median of an empty list")
    sorted_nums = sorted(numbers)
    n = len(sorted_nums)
    mid = n // 2
    if n % 2 == 0:
        return (sorted_nums[mid - 1] + sorted_nums[mid]) / 2
    return sorted_nums[mid]


def mode(numbers: list[float]) -> list[float]:
    """Return the mode(s) of a list of numbers.

    Raises:
        ValueError: If the list is empty.
    """
    if not numbers:
        raise ValueError("Cannot calculate mode of an empty list")
    counter = Counter(numbers)
    max_count = max(counter.values())
    return sorted([num for num, count in counter.items() if count == max_count])


def variance(numbers: list[float]) -> float:
    """Calculate the population variance of a list of numbers.

    Raises:
        ValueError: If the list is empty.
    """
    if not numbers:
        raise ValueError("Cannot calculate variance of an empty list")
    avg = mean(numbers)
    return sum((x - avg) ** 2 for x in numbers) / len(numbers)


def standard_deviation(numbers: list[float]) -> float:
    """Calculate the population standard deviation of a list of numbers.

    Raises:
        ValueError: If the list is empty.
    """
    return sqrt(variance(numbers))
