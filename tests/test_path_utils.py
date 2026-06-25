"""Tests for fileutils.path_utils module."""

from src.fileutils.path_utils import (
    change_extension,
    ensure_trailing_slash,
    get_extension,
    is_hidden_file,
    split_path_components,
)


class TestGetExtension:
    def test_basic(self):
        assert get_extension("file.txt") == "txt"

    def test_multiple_dots(self):
        assert get_extension("archive.tar.gz") == "gz"

    def test_no_extension(self):
        assert get_extension("Makefile") == ""

    def test_hidden_file_with_ext(self):
        assert get_extension(".gitignore") == ""

    def test_path_with_dirs(self):
        assert get_extension("/path/to/file.py") == "py"


class TestChangeExtension:
    def test_basic(self):
        assert change_extension("file.txt", "md") == "file.md"

    def test_with_dot_prefix(self):
        assert change_extension("file.txt", ".md") == "file.md"

    def test_no_original_extension(self):
        assert change_extension("Makefile", "bak") == "Makefile.bak"

    def test_with_path(self):
        assert change_extension("/path/to/file.py", "pyx") == "/path/to/file.pyx"


class TestIsHiddenFile:
    def test_hidden_file(self):
        assert is_hidden_file(".gitignore") is True

    def test_regular_file(self):
        assert is_hidden_file("file.txt") is False

    def test_hidden_in_path(self):
        assert is_hidden_file("/path/to/.env") is True

    def test_dot_only(self):
        assert is_hidden_file(".") is False

    def test_double_dot(self):
        assert is_hidden_file("..") is False

    def test_hidden_dir(self):
        assert is_hidden_file(".config") is True


class TestSplitPathComponents:
    def test_relative_path(self):
        result = split_path_components("src/mathlib/arithmetic.py")
        assert result == ["src", "mathlib", "arithmetic.py"]

    def test_absolute_path(self):
        result = split_path_components("/home/user/file.txt")
        assert "/" in result[0]
        assert "file.txt" in result

    def test_single_file(self):
        result = split_path_components("file.txt")
        assert result == ["file.txt"]

    def test_empty_string(self):
        result = split_path_components("")
        assert result == []


class TestEnsureTrailingSlash:
    def test_adds_slash(self):
        assert ensure_trailing_slash("/path/to/dir") == "/path/to/dir/"

    def test_already_has_slash(self):
        assert ensure_trailing_slash("/path/to/dir/") == "/path/to/dir/"

    def test_empty_string(self):
        assert ensure_trailing_slash("") == "/"
