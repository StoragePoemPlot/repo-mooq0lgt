"""Tests for dataprocessing.transformation module."""

import pytest

from src.dataprocessing.transformation import (
    chunk_list,
    flatten,
    group_by,
    normalize,
    transpose_matrix,
)


class TestNormalize:
    def test_basic(self):
        result = normalize([0, 5, 10])
        assert result == [0.0, 0.5, 1.0]

    def test_already_normalized(self):
        result = normalize([0, 1])
        assert result == [0.0, 1.0]

    def test_negative_values(self):
        result = normalize([-10, 0, 10])
        assert result == [0.0, 0.5, 1.0]

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="empty"):
            normalize([])

    def test_all_same_raises(self):
        with pytest.raises(ValueError, match="same"):
            normalize([5, 5, 5])


class TestFlatten:
    def test_nested_lists(self):
        assert flatten([[1, 2], [3, 4]]) == [1, 2, 3, 4]

    def test_deeply_nested(self):
        assert flatten([1, [2, [3, [4]]]]) == [1, 2, 3, 4]

    def test_already_flat(self):
        assert flatten([1, 2, 3]) == [1, 2, 3]

    def test_empty(self):
        assert flatten([]) == []

    def test_mixed_types(self):
        assert flatten([1, ["a", "b"], 3]) == [1, "a", "b", 3]


class TestGroupBy:
    def test_group_by_length(self):
        result = group_by(["cat", "dog", "elephant", "ant"], len)
        assert result == {3: ["cat", "dog", "ant"], 8: ["elephant"]}

    def test_group_numbers_by_parity(self):
        result = group_by([1, 2, 3, 4, 5], lambda x: x % 2)
        assert result == {1: [1, 3, 5], 0: [2, 4]}

    def test_empty_list(self):
        result = group_by([], len)
        assert result == {}

    def test_single_group(self):
        result = group_by([2, 4, 6], lambda x: "even")
        assert result == {"even": [2, 4, 6]}


class TestChunkList:
    def test_even_chunks(self):
        assert chunk_list([1, 2, 3, 4], 2) == [[1, 2], [3, 4]]

    def test_uneven_chunks(self):
        assert chunk_list([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]

    def test_chunk_size_larger_than_list(self):
        assert chunk_list([1, 2], 5) == [[1, 2]]

    def test_chunk_size_one(self):
        assert chunk_list([1, 2, 3], 1) == [[1], [2], [3]]

    def test_empty_list(self):
        assert chunk_list([], 3) == []

    def test_zero_chunk_size_raises(self):
        with pytest.raises(ValueError, match="positive"):
            chunk_list([1, 2, 3], 0)

    def test_negative_chunk_size_raises(self):
        with pytest.raises(ValueError, match="positive"):
            chunk_list([1, 2, 3], -1)


class TestTransposeMatrix:
    def test_square_matrix(self):
        matrix = [[1, 2], [3, 4]]
        assert transpose_matrix(matrix) == [[1, 3], [2, 4]]

    def test_rectangular_matrix(self):
        matrix = [[1, 2, 3], [4, 5, 6]]
        assert transpose_matrix(matrix) == [[1, 4], [2, 5], [3, 6]]

    def test_single_row(self):
        matrix = [[1, 2, 3]]
        assert transpose_matrix(matrix) == [[1], [2], [3]]

    def test_single_column(self):
        matrix = [[1], [2], [3]]
        assert transpose_matrix(matrix) == [[1, 2, 3]]

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="empty"):
            transpose_matrix([])

    def test_uneven_rows_raises(self):
        with pytest.raises(ValueError, match="same length"):
            transpose_matrix([[1, 2], [3]])
