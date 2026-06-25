"""File size utilities."""


def bytes_to_human_readable(size_bytes: int) -> str:
    """Convert bytes to a human-readable string (e.g., '1.5 MB').

    Args:
        size_bytes: Size in bytes.

    Raises:
        ValueError: If size_bytes is negative.

    Returns:
        Human-readable size string.
    """
    if size_bytes < 0:
        raise ValueError("Size cannot be negative")
    if size_bytes == 0:
        return "0 B"

    units = ["B", "KB", "MB", "GB", "TB", "PB"]
    unit_index = 0
    size = float(size_bytes)

    while size >= 1024 and unit_index < len(units) - 1:
        size /= 1024
        unit_index += 1

    if size == int(size):
        return f"{int(size)} {units[unit_index]}"
    return f"{size:.1f} {units[unit_index]}"


def human_readable_to_bytes(size_str: str) -> int:
    """Convert a human-readable size string to bytes.

    Supports: B, KB, MB, GB, TB, PB

    Raises:
        ValueError: If the format is invalid.

    Returns:
        Size in bytes.
    """
    size_str = size_str.strip()
    units = {"B": 1, "KB": 1024, "MB": 1024**2, "GB": 1024**3, "TB": 1024**4, "PB": 1024**5}

    for unit in sorted(units.keys(), key=len, reverse=True):
        if size_str.upper().endswith(unit):
            try:
                number = float(size_str[: -len(unit)].strip())
            except ValueError:
                raise ValueError(f"Invalid size format: {size_str}")
            return int(number * units[unit])

    raise ValueError(f"Invalid size format: {size_str}")


def is_within_size_limit(size_bytes: int, limit_str: str) -> bool:
    """Check if a size in bytes is within a given limit.

    Args:
        size_bytes: Size to check in bytes.
        limit_str: Limit as a human-readable string (e.g., '10 MB').

    Returns:
        True if within limit, False otherwise.
    """
    limit_bytes = human_readable_to_bytes(limit_str)
    return size_bytes <= limit_bytes
