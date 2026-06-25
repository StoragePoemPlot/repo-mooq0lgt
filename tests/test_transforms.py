"""Tests for stringlib.transforms module."""

import pytest

from src.stringlib.transforms import (
    camel_to_snake,
    capitalize_words,
    reverse_string,
    snake_to_camel,
    truncate,
)


class TestCapitalizeWords:
    def test_basic(self):
        assert capitalize_words("hello world") == "Hello World"

    def test_already_capitalized(self):
        assert capitalize_words("Hello World") == "Hello World"

    def test_single_word(self):
        assert capitalize_words("hello") == "Hello"

    def test_empty_string(self):
        assert capitalize_words("") == ""

    def test_multiple_spaces(self):
        assert capitalize_words("hello  world") == "Hello World"


class TestReverseString:
    def test_basic(self):
        assert reverse_string("hello") == "olleh"

    def test_palindrome(self):
        assert reverse_string("racecar") == "racecar"

    def test_empty(self):
        assert reverse_string("") == ""

    def test_single_char(self):
        assert reverse_string("a") == "a"


class TestSnakeToCamel:
    def test_basic(self):
        assert snake_to_camel("hello_world") == "helloWorld"

    def test_multiple_underscores(self):
        assert snake_to_camel("this_is_a_test") == "thisIsATest"

    def test_single_word(self):
        assert snake_to_camel("hello") == "hello"

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="empty"):
            snake_to_camel("")


class TestCamelToSnake:
    def test_basic(self):
        assert camel_to_snake("helloWorld") == "hello_world"

    def test_multiple_capitals(self):
        assert camel_to_snake("thisIsATest") == "this_is_a_test"

    def test_single_word(self):
        assert camel_to_snake("hello") == "hello"

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="empty"):
            camel_to_snake("")


class TestTruncate:
    def test_short_string_unchanged(self):
        assert truncate("hi", 10) == "hi"

    def test_exact_length(self):
        assert truncate("hello", 5) == "hello"

    def test_truncated_with_suffix(self):
        assert truncate("hello world", 8) == "hello..."

    def test_custom_suffix(self):
        assert truncate("hello world", 8, suffix="--") == "hello --"

    def test_max_length_too_short_raises(self):
        with pytest.raises(ValueError, match="max_length"):
            truncate("hello", 2, suffix="...")
