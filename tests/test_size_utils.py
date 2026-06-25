"""Tests for fileutils.size_utils module."""

import pytest

from src.fileutils.size_utils import (
    bytes_to_human_readable,
    human_readable_to_bytes,
    is_within_size_limit,
)


class TestBytesToHumanReadable:
    def test_bytes(self):
        assert bytes_to_human_readable(500) == "500 B"

    def test_kilobytes(self):
        assert bytes_to_human_readable(1024) == "1 KB"

    def test_megabytes(self):
        assert bytes_to_human_readable(1048576) == "1 MB"

    def test_gigabytes(self):
        assert bytes_to_human_readable(1073741824) == "1 GB"

    def test_fractional(self):
        assert bytes_to_human_readable(1536) == "1.5 KB"

    def test_zero(self):
        assert bytes_to_human_readable(0) == "0 B"

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="negative"):
            bytes_to_human_readable(-1)


class TestHumanReadableToBytes:
    def test_bytes(self):
        assert human_readable_to_bytes("100 B") == 100

    def test_kilobytes(self):
        assert human_readable_to_bytes("1 KB") == 1024

    def test_megabytes(self):
        assert human_readable_to_bytes("1 MB") == 1048576

    def test_gigabytes(self):
        assert human_readable_to_bytes("1 GB") == 1073741824

    def test_fractional(self):
        assert human_readable_to_bytes("1.5 KB") == 1536

    def test_no_space(self):
        assert human_readable_to_bytes("10MB") == 10 * 1048576

    def test_invalid_format_raises(self):
        with pytest.raises(ValueError, match="Invalid"):
            human_readable_to_bytes("abc xyz")

    def test_invalid_number_raises(self):
        with pytest.raises(ValueError, match="Invalid"):
            human_readable_to_bytes("abc MB")


class TestIsWithinSizeLimit:
    def test_within_limit(self):
        assert is_within_size_limit(500000, "1 MB") is True

    def test_at_limit(self):
        assert is_within_size_limit(1048576, "1 MB") is True

    def test_exceeds_limit(self):
        assert is_within_size_limit(2000000, "1 MB") is False

    def test_zero_size(self):
        assert is_within_size_limit(0, "1 KB") is True
