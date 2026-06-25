"""String validation utilities."""

import keyword
import re


def is_palindrome(text: str) -> bool:
    """Check if a string is a palindrome (ignoring case and non-alphanumeric characters)."""
    cleaned = re.sub(r"[^a-zA-Z0-9]", "", text).lower()
    return cleaned == cleaned[::-1]


def is_anagram(text1: str, text2: str) -> bool:
    """Check if two strings are anagrams (ignoring case and spaces)."""
    clean1 = sorted(text1.replace(" ", "").lower())
    clean2 = sorted(text2.replace(" ", "").lower())
    return clean1 == clean2


def contains_only_digits(text: str) -> bool:
    """Check if a string contains only digits."""
    if not text:
        return False
    return text.isdigit()


def contains_only_alpha(text: str) -> bool:
    """Check if a string contains only alphabetic characters."""
    if not text:
        return False
    return text.isalpha()


def is_valid_identifier(text: str) -> bool:
    """Check if a string is a valid Python identifier (not a keyword)."""
    if not text:
        return False
    return text.isidentifier() and not keyword.iskeyword(text)
