"""Tests for stringlib.validation module."""

from src.stringlib.validation import (
    contains_only_alpha,
    contains_only_digits,
    is_anagram,
    is_palindrome,
    is_valid_identifier,
)


class TestIsPalindrome:
    def test_simple_palindrome(self):
        assert is_palindrome("racecar") is True

    def test_with_spaces_and_punctuation(self):
        assert is_palindrome("A man, a plan, a canal: Panama") is True

    def test_not_palindrome(self):
        assert is_palindrome("hello") is False

    def test_empty_string(self):
        assert is_palindrome("") is True

    def test_single_char(self):
        assert is_palindrome("a") is True

    def test_mixed_case(self):
        assert is_palindrome("RaceCar") is True


class TestIsAnagram:
    def test_valid_anagram(self):
        assert is_anagram("listen", "silent") is True

    def test_not_anagram(self):
        assert is_anagram("hello", "world") is False

    def test_with_spaces(self):
        assert is_anagram("astronomer", "moon starer") is True

    def test_different_lengths(self):
        assert is_anagram("abc", "abcd") is False

    def test_same_string(self):
        assert is_anagram("test", "test") is True


class TestContainsOnlyDigits:
    def test_all_digits(self):
        assert contains_only_digits("12345") is True

    def test_with_letters(self):
        assert contains_only_digits("123a") is False

    def test_empty_string(self):
        assert contains_only_digits("") is False

    def test_with_spaces(self):
        assert contains_only_digits("1 2 3") is False


class TestContainsOnlyAlpha:
    def test_all_alpha(self):
        assert contains_only_alpha("hello") is True

    def test_with_digits(self):
        assert contains_only_alpha("hello1") is False

    def test_empty_string(self):
        assert contains_only_alpha("") is False

    def test_with_spaces(self):
        assert contains_only_alpha("hello world") is False

    def test_mixed_case(self):
        assert contains_only_alpha("HelloWorld") is True


class TestIsValidIdentifier:
    def test_valid_identifier(self):
        assert is_valid_identifier("my_var") is True

    def test_starts_with_digit(self):
        assert is_valid_identifier("1var") is False

    def test_keyword(self):
        assert is_valid_identifier("class") is False

    def test_empty_string(self):
        assert is_valid_identifier("") is False

    def test_with_underscore_prefix(self):
        assert is_valid_identifier("_private") is True

    def test_single_underscore(self):
        assert is_valid_identifier("_") is True
