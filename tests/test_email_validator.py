"""Tests for validators.email_validator module."""

import pytest

from src.validators.email_validator import extract_domain, extract_username, is_valid_email


class TestIsValidEmail:
    def test_valid_email(self):
        assert is_valid_email("user@example.com") is True

    def test_valid_with_dots(self):
        assert is_valid_email("first.last@example.com") is True

    def test_valid_with_plus(self):
        assert is_valid_email("user+tag@example.com") is True

    def test_valid_subdomain(self):
        assert is_valid_email("user@sub.example.com") is True

    def test_missing_at(self):
        assert is_valid_email("userexample.com") is False

    def test_missing_domain(self):
        assert is_valid_email("user@") is False

    def test_missing_tld(self):
        assert is_valid_email("user@example") is False

    def test_empty_string(self):
        assert is_valid_email("") is False

    def test_spaces(self):
        assert is_valid_email("user @example.com") is False


class TestExtractDomain:
    def test_basic(self):
        assert extract_domain("user@example.com") == "example.com"

    def test_subdomain(self):
        assert extract_domain("user@mail.example.com") == "mail.example.com"

    def test_invalid_email_raises(self):
        with pytest.raises(ValueError, match="Invalid email"):
            extract_domain("not-an-email")


class TestExtractUsername:
    def test_basic(self):
        assert extract_username("user@example.com") == "user"

    def test_with_dots(self):
        assert extract_username("first.last@example.com") == "first.last"

    def test_invalid_email_raises(self):
        with pytest.raises(ValueError, match="Invalid email"):
            extract_username("not-an-email")
