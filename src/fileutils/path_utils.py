"""File path utilities."""

from __future__ import annotations

import os


def get_extension(filename: str) -> str:
    """Get the file extension (without the dot).

    Returns:
        The file extension, or empty string if none.
    """
    _, ext = os.path.splitext(filename)
    return ext.lstrip(".")


def change_extension(filename: str, new_ext: str) -> str:
    """Change the file extension.

    Args:
        filename: Original filename.
        new_ext: New extension (with or without leading dot).

    Returns:
        Filename with the new extension.
    """
    base, _ = os.path.splitext(filename)
    if not new_ext.startswith("."):
        new_ext = "." + new_ext
    return base + new_ext


def is_hidden_file(filename: str) -> bool:
    """Check if a filename represents a hidden file (starts with a dot)."""
    basename = os.path.basename(filename)
    return basename.startswith(".") and basename != "." and basename != ".."


def split_path_components(path: str) -> list[str]:
    """Split a file path into its individual components.

    Args:
        path: File path to split.

    Returns:
        List of path components.
    """
    components = []
    while True:
        head, tail = os.path.split(path)
        if tail:
            components.insert(0, tail)
        elif head:
            components.insert(0, head)
            break
        else:
            break
        path = head
    return components


def ensure_trailing_slash(path: str) -> str:
    """Ensure a path ends with a trailing slash."""
    if not path.endswith(os.sep):
        return path + os.sep
    return path
