"""Tests for dataprocessing.filtering module."""

import pytest

from src.dataprocessing.filtering import filter_by_threshold, remove_duplicates, top_n


class TestFilterByThreshold:
    def test_min_only(self):
        assert filter_by_threshold([1, 2, 3, 4, 5], min_val=3) == [3, 4, 5]

    def test_max_only(self):
        assert filter_by_threshold([1, 2, 3, 4, 5], max_val=3) == [1, 2, 3]

    def test_both_bounds(self):
        assert filter_by_threshold([1, 2, 3, 4, 5], min_val=2, max_val=4) == [2, 3, 4]

    def test_no_bounds(self):
        assert filter_by_threshold([1, 2, 3]) == [1, 2, 3]

    def test_empty_list(self):
        assert filter_by_threshold([], min_val=1) == []

    def test_no_matches(self):
        assert filter_by_threshold([1, 2, 3], min_val=10) == []

    def test_inclusive_bounds(self):
        assert filter_by_threshold([1, 2, 3], min_val=1, max_val=3) == [1, 2, 3]


class TestRemoveDuplicates:
    def test_with_duplicates(self):
        assert remove_duplicates([1, 2, 2, 3, 3, 3]) == [1, 2, 3]

    def test_no_duplicates(self):
        assert remove_duplicates([1, 2, 3]) == [1, 2, 3]

    def test_preserves_order(self):
        assert remove_duplicates([3, 1, 2, 1, 3]) == [3, 1, 2]

    def test_empty_list(self):
        assert remove_duplicates([]) == []

    def test_all_same(self):
        assert remove_duplicates([5, 5, 5]) == [5]

    def test_strings(self):
        assert remove_duplicates(["a", "b", "a", "c"]) == ["a", "b", "c"]


class TestTopN:
    def test_top_3(self):
        assert top_n([5, 3, 8, 1, 9], 3) == [9, 8, 5]

    def test_bottom_3(self):
        assert top_n([5, 3, 8, 1, 9], 3, reverse=True) == [1, 3, 5]

    def test_n_larger_than_list(self):
        assert top_n([1, 2, 3], 5) == [3, 2, 1]

    def test_n_zero(self):
        assert top_n([1, 2, 3], 0) == []

    def test_negative_n_raises(self):
        with pytest.raises(ValueError, match="non-negative"):
            top_n([1, 2, 3], -1)

    def test_empty_list(self):
        assert top_n([], 3) == []
