"""Data transformation utilities."""

from __future__ import annotations

from collections import defaultdict
from typing import Callable, TypeVar

T = TypeVar("T")
K = TypeVar("K")


def normalize(data: list[float]) -> list[float]:
    """Normalize a list of numbers to the range [0, 1].

    Raises:
        ValueError: If the list is empty or all values are the same.
    """
    if not data:
        raise ValueError("Cannot normalize an empty list")
    min_val = min(data)
    max_val = max(data)
    if min_val == max_val:
        raise ValueError("Cannot normalize when all values are the same")
    return [(x - min_val) / (max_val - min_val) for x in data]


def flatten(nested: list) -> list:
    """Flatten a nested list structure into a single flat list."""
    result = []
    for item in nested:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result


def group_by(data: list[T], key_func: Callable[[T], K]) -> dict[K, list[T]]:
    """Group items in a list by a key function.

    Args:
        data: List of items to group.
        key_func: Function that extracts a grouping key from each item.

    Returns:
        Dictionary mapping keys to lists of items.
    """
    groups: dict[K, list[T]] = defaultdict(list)
    for item in data:
        groups[key_func(item)].append(item)
    return dict(groups)


def chunk_list(data: list[T], chunk_size: int) -> list[list[T]]:
    """Split a list into chunks of a given size.

    Raises:
        ValueError: If chunk_size is not positive.
    """
    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")
    return [data[i : i + chunk_size] for i in range(0, len(data), chunk_size)]


def transpose_matrix(matrix: list[list[T]]) -> list[list[T]]:
    """Transpose a 2D matrix (list of lists).

    Raises:
        ValueError: If the matrix is empty or rows have different lengths.
    """
    if not matrix:
        raise ValueError("Cannot transpose an empty matrix")
    row_len = len(matrix[0])
    if any(len(row) != row_len for row in matrix):
        raise ValueError("All rows must have the same length")
    return [list(row) for row in zip(*matrix)]
