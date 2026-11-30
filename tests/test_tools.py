from pathlib import Path

from duplicates import find_duplicates
from organizer import organize


def test_organize_moves_files_by_type(tmp_path: Path):
    (tmp_path / "photo.jpg").write_text("a")
    (tmp_path / "notes.txt").write_text("b")
    (tmp_path / "script.py").write_text("c")
    organize(tmp_path)
    assert (tmp_path / "images" / "photo.jpg").exists()
    assert (tmp_path / "documents" / "notes.txt").exists()
    assert (tmp_path / "code" / "script.py").exists()


def test_organize_leaves_unknown_extensions(tmp_path: Path):
    (tmp_path / "data.xyz").write_text("a")
    organize(tmp_path)
    assert (tmp_path / "data.xyz").exists()


def test_find_duplicates_groups_identical_files(tmp_path: Path):
    (tmp_path / "a.txt").write_text("same")
    (tmp_path / "b.txt").write_text("same")
    (tmp_path / "c.txt").write_text("different")
    groups = find_duplicates(tmp_path)
    assert len(groups) == 1
    assert {p.name for p in groups[0]} == {"a.txt", "b.txt"}


def test_find_duplicates_returns_empty_when_none(tmp_path: Path):
    (tmp_path / "a.txt").write_text("one")
    (tmp_path / "b.txt").write_text("two")
    assert find_duplicates(tmp_path) == []




def test_organize_dry_run_moves_nothing(tmp_path: Path):
    (tmp_path / "photo.jpg").write_text("a")
    organize(tmp_path, dry_run=True)
    assert (tmp_path / "photo.jpg").exists()
    assert not (tmp_path / "images").exists()


def test_organize_does_not_overwrite_existing_files(tmp_path: Path):
    (tmp_path / "images").mkdir()
    (tmp_path / "images" / "photo.jpg").write_text("old")
    (tmp_path / "photo.jpg").write_text("new")
    organize(tmp_path)
    assert (tmp_path / "images" / "photo.jpg").read_text() == "old"
    assert (tmp_path / "images" / "photo_1.jpg").read_text() == "new"
