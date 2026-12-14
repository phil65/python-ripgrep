"""Tests for `files` / `files_with_info`: files given as paths, and the order of results."""

import os
from pathlib import Path

import pytest

from ripgrep_rs import PySortMode, PySortModeKind, files, files_with_info


@pytest.fixture
def tree(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """`src/` with three files (modified c, a, b) and a file next to it; also the cwd."""
    src = tmp_path / "src"
    src.mkdir()
    for age, name in enumerate(["c.py", "a.py", "b.py"]):
        (src / name).write_bytes(b"x = 1\n")
        os.utime(src / name, (1_000 + age, 1_000 + age))
    (tmp_path / "top.py").write_bytes(b"x = 1\n")
    monkeypatch.chdir(tmp_path)
    return tmp_path


BY_PATH = PySortMode(PySortModeKind.Path)


@pytest.mark.parametrize("sort", [None, BY_PATH])
def test_a_file_given_as_path_is_listed(tree: Path, sort: PySortMode | None):
    """It was dropped like the root directory of a walk."""
    path = str(Path("src", "a.py"))
    assert files([path], sort=sort) == [path]
    assert list(files_with_info([path], sort=sort)) == [path]
    assert files([path], absolute=True, sort=sort) == [str(tree / path)]
    assert files([path], relative_to="src", sort=sort) == ["a.py"]


@pytest.mark.parametrize("include_dirs", [False, True])
def test_files_and_folders_as_paths(tree: Path, include_dirs: bool):
    """The folder itself is still left out."""
    found = files(["src", "top.py"], include_dirs=include_dirs)
    assert sorted(found) == [str(Path("src", n)) for n in ("a.py", "b.py", "c.py")] + ["top.py"]


@pytest.mark.parametrize(
    ("sort", "names"),
    [
        (BY_PATH, ["a.py", "b.py", "c.py"]),
        (PySortMode(PySortModeKind.Path, reverse=True), ["c.py", "b.py", "a.py"]),
        (PySortMode(PySortModeKind.LastModified), ["c.py", "a.py", "b.py"]),
    ],
)
def test_files_with_info_keeps_the_sort_order(tree: Path, sort: PySortMode, names: list[str]):
    """The dict was filled in hash order."""
    expected = [str(Path("src", name)) for name in names]
    for _ in range(5):
        assert list(files_with_info(["src"], sort=sort)) == expected
    assert files(["src"], sort=sort) == expected
