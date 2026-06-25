"""Tests for mathlib.statistics module."""

import pytest

from src.mathlib.statistics import mean, median, mode, standard_deviation, variance


class TestMean:
    def test_single_value(self):
        assert mean([5]) == 5.0

    def test_multiple_values(self):
        assert mean([1, 2, 3, 4, 5]) == 3.0

    def test_negative_values(self):
        assert mean([-1, -2, -3]) == -2.0

    def test_mixed_values(self):
        assert mean([-1, 0, 1]) == 0.0

    def test_floats(self):
        assert mean([1.5, 2.5]) == 2.0

    def test_empty_list_raises(self):
        with pytest.raises(ValueError, match="empty"):
            mean([])


class TestMedian:
    def test_odd_count(self):
        assert median([1, 2, 3]) == 2

    def test_even_count(self):
        assert median([1, 2, 3, 4]) == 2.5

    def test_single_value(self):
        assert median([7]) == 7

    def test_unsorted_input(self):
        assert median([3, 1, 2]) == 2

    def test_empty_list_raises(self):
        with pytest.raises(ValueError, match="empty"):
            median([])


class TestMode:
    def test_single_mode(self):
        assert mode([1, 2, 2, 3]) == [2]

    def test_multiple_modes(self):
        assert mode([1, 1, 2, 2, 3]) == [1, 2]

    def test_all_same(self):
        assert mode([5, 5, 5]) == [5]

    def test_all_unique(self):
        assert mode([1, 2, 3]) == [1, 2, 3]

    def test_empty_list_raises(self):
        with pytest.raises(ValueError, match="empty"):
            mode([])


class TestVariance:
    def test_zero_variance(self):
        assert variance([5, 5, 5]) == 0.0

    def test_known_variance(self):
        assert variance([2, 4, 4, 4, 5, 5, 7, 9]) == 4.0

    def test_single_value(self):
        assert variance([3]) == 0.0

    def test_empty_list_raises(self):
        with pytest.raises(ValueError, match="empty"):
            variance([])


class TestStandardDeviation:
    def test_zero_std(self):
        assert standard_deviation([5, 5, 5]) == 0.0

    def test_known_std(self):
        assert standard_deviation([2, 4, 4, 4, 5, 5, 7, 9]) == 2.0

    def test_single_value(self):
        assert standard_deviation([3]) == 0.0

    def test_empty_list_raises(self):
        with pytest.raises(ValueError, match="empty"):
            standard_deviation([])
