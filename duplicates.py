"""Find duplicate files in a folder by comparing content hashes."""
import hashlib
import sys
from collections import defaultdict
from pathlib import Path


def file_hash(path: Path, chunk_size: int = 65536) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as f:
        while chunk := f.read(chunk_size):
            digest.update(chunk)
    return digest.hexdigest()


def find_duplicates(folder: Path) -> list[list[Path]]:
    groups: dict[str, list[Path]] = defaultdict(list)
    for path in folder.rglob("*"):
        if path.is_file():
            groups[file_hash(path)].append(path)
    return [files for files in groups.values() if len(files) > 1]


def main() -> None:
    folder = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
    duplicates = find_duplicates(folder)
    if not duplicates:
        print("No duplicates found.")
        return
    for number, files in enumerate(duplicates, start=1):
        print(f"Group {number}:")
        for path in files:
            print(f"  {path}")


if __name__ == "__main__":
    main()
