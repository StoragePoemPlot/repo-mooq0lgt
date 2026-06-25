"""String transformation utilities."""

import re


def capitalize_words(text: str) -> str:
    """Capitalize the first letter of each word in a string."""
    return " ".join(word.capitalize() for word in text.split())


def reverse_string(text: str) -> str:
    """Reverse a string."""
    return text[::-1]


def snake_to_camel(text: str) -> str:
    """Convert a snake_case string to camelCase.

    Raises:
        ValueError: If the input string is empty.
    """
    if not text:
        raise ValueError("Input string cannot be empty")
    components = text.split("_")
    return components[0] + "".join(x.capitalize() for x in components[1:])


def camel_to_snake(text: str) -> str:
    """Convert a camelCase string to snake_case.

    Raises:
        ValueError: If the input string is empty.
    """
    if not text:
        raise ValueError("Input string cannot be empty")
    result = re.sub(r"(?<!^)(?=[A-Z])", "_", text).lower()
    return result


def truncate(text: str, max_length: int, suffix: str = "...") -> str:
    """Truncate a string to a maximum length with a suffix.

    Raises:
        ValueError: If max_length is less than the length of the suffix.
    """
    if max_length < len(suffix):
        raise ValueError("max_length must be at least as long as the suffix")
    if len(text) <= max_length:
        return text
    return text[: max_length - len(suffix)] + suffix
