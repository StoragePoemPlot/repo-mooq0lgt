"""Tests for validators.password_validator module."""

from src.validators.password_validator import (
    get_password_strength,
    has_minimum_length,
    is_strong_password,
)


class TestHasMinimumLength:
    def test_meets_default_length(self):
        assert has_minimum_length("12345678") is True

    def test_below_default_length(self):
        assert has_minimum_length("1234567") is False

    def test_custom_min_length(self):
        assert has_minimum_length("abc", min_length=3) is True

    def test_below_custom_length(self):
        assert has_minimum_length("ab", min_length=3) is False

    def test_empty_string(self):
        assert has_minimum_length("") is False


class TestIsStrongPassword:
    def test_strong_password(self):
        assert is_strong_password("Str0ng!Pass") is True

    def test_too_short(self):
        assert is_strong_password("S1!a") is False

    def test_no_uppercase(self):
        assert is_strong_password("str0ng!pass") is False

    def test_no_lowercase(self):
        assert is_strong_password("STR0NG!PASS") is False

    def test_no_digit(self):
        assert is_strong_password("Strong!Pass") is False

    def test_no_special_char(self):
        assert is_strong_password("Str0ngPass1") is False

    def test_all_requirements_met(self):
        assert is_strong_password("MyP@ss1234") is True


class TestGetPasswordStrength:
    def test_weak_password(self):
        assert get_password_strength("ab") == "weak"

    def test_fair_password(self):
        assert get_password_strength("Abcdefgh") == "fair"

    def test_good_password(self):
        assert get_password_strength("Abcdefgh1") == "good"

    def test_strong_password(self):
        assert get_password_strength("Abcdefgh1!") == "strong"

    def test_very_strong_password(self):
        assert get_password_strength("Abcdefgh1234!@#$") == "very_strong"

    def test_empty_password(self):
        assert get_password_strength("") == "weak"
