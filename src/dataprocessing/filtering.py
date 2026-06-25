"""Data filtering utilities."""

from __future__ import annotations

from typing import TypeVar

T = TypeVar("T")


def filter_by_threshold(
    data: list[float], min_val: float | None = None, max_val: float | None = None
) -> list[float]:
    """Filter a list of numbers by minimum and/or maximum threshold.

    Args:
        data: List of numbers to filter.
        min_val: Minimum value (inclusive). None means no lower bound.
        max_val: Maximum value (inclusive). None means no upper bound.

    Returns:
        Filtered list of numbers.
    """
    result = data
    if min_val is not None:
        result = [x for x in result if x >= min_val]
    if max_val is not None:
        result = [x for x in result if x <= max_val]
    return result


def remove_duplicates(data: list[T]) -> list[T]:
    """Remove duplicates from a list while preserving order.

    Args:
        data: List with potential duplicates.

    Returns:
        List with duplicates removed.
    """
    seen: set = set()
    result: list[T] = []
    for item in data:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


def top_n(data: list[float], n: int, reverse: bool = False) -> list[float]:
    """Return the top N elements from a list.

    Args:
        data: List of numbers.
        n: Number of top elements to return.
        reverse: If True, return the bottom N elements instead.

    Raises:
        ValueError: If n is negative.

    Returns:
        List of top/bottom N elements.
    """
    if n < 0:
        raise ValueError("n must be non-negative")
    sorted_data = sorted(data, reverse=not reverse)
    return sorted_data[:n]
