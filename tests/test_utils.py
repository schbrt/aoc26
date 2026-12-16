from pathlib import Path

from aoc26.utils import read_grid, read_lines


def write(tmp_path: Path, text: str) -> str:
    p = tmp_path / "input.txt"
    p.write_text(text)
    return str(p)


def test_read_lines_basic(tmp_path):
    assert read_lines(write(tmp_path, "a\nb\nc")) == ["a", "b", "c"]


def test_read_lines_trailing_newline(tmp_path):
    # no empty string at the end
    assert read_lines(write(tmp_path, "a\nb\n")) == ["a", "b"]


def test_read_lines_keeps_inner_blank_and_spaces(tmp_path):
    assert read_lines(write(tmp_path, " a \n\nb\n")) == [" a ", "", "b"]


def test_read_lines_empty_file(tmp_path):
    assert read_lines(write(tmp_path, "")) == []


def test_read_grid_shape(tmp_path):
    grid = read_grid(write(tmp_path, "#.#\n.#.\n"))
    assert grid == [["#", ".", "#"], [".", "#", "."]]


def test_read_grid_indexing(tmp_path):
    grid = read_grid(write(tmp_path, "ab\ncd\n"))
    assert grid[1][0] == "c"  # grid[row][col]
