"""Tests for validators.number_validator module."""

import pytest

from src.validators.number_validator import (
    is_even,
    is_in_range,
    is_perfect_square,
    is_positive,
    is_prime,
)


class TestIsPrime:
    def test_small_primes(self):
        assert is_prime(2) is True
        assert is_prime(3) is True
        assert is_prime(5) is True
        assert is_prime(7) is True

    def test_composite_numbers(self):
        assert is_prime(4) is False
        assert is_prime(6) is False
        assert is_prime(9) is False
        assert is_prime(15) is False

    def test_large_prime(self):
        assert is_prime(97) is True

    def test_zero_and_one(self):
        assert is_prime(0) is False
        assert is_prime(1) is False

    def test_negative(self):
        assert is_prime(-7) is False

    def test_large_composite(self):
        assert is_prime(100) is False

    def test_composite_not_divisible_by_2_or_3(self):
        assert is_prime(25) is False
        assert is_prime(49) is False
        assert is_prime(35) is False


class TestIsEven:
    def test_even(self):
        assert is_even(2) is True
        assert is_even(0) is True
        assert is_even(-4) is True

    def test_odd(self):
        assert is_even(1) is False
        assert is_even(3) is False
        assert is_even(-7) is False


class TestIsPositive:
    def test_positive(self):
        assert is_positive(1) is True
        assert is_positive(0.5) is True

    def test_zero(self):
        assert is_positive(0) is False

    def test_negative(self):
        assert is_positive(-1) is False


class TestIsInRange:
    def test_in_range(self):
        assert is_in_range(5, 1, 10) is True

    def test_at_lower_bound(self):
        assert is_in_range(1, 1, 10) is True

    def test_at_upper_bound(self):
        assert is_in_range(10, 1, 10) is True

    def test_below_range(self):
        assert is_in_range(0, 1, 10) is False

    def test_above_range(self):
        assert is_in_range(11, 1, 10) is False

    def test_invalid_range_raises(self):
        with pytest.raises(ValueError, match="low must be less"):
            is_in_range(5, 10, 1)


class TestIsPerfectSquare:
    def test_perfect_squares(self):
        assert is_perfect_square(0) is True
        assert is_perfect_square(1) is True
        assert is_perfect_square(4) is True
        assert is_perfect_square(9) is True
        assert is_perfect_square(16) is True
        assert is_perfect_square(100) is True

    def test_not_perfect_squares(self):
        assert is_perfect_square(2) is False
        assert is_perfect_square(3) is False
        assert is_perfect_square(5) is False
        assert is_perfect_square(10) is False

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="non-negative"):
            is_perfect_square(-1)
