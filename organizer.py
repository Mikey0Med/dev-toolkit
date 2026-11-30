"""Sort files in a folder into subfolders by type."""
import argparse
import shutil
from pathlib import Path

TYPES = {
    "images": {".jpg", ".jpeg", ".png", ".gif", ".webp"},
    "documents": {".pdf", ".docx", ".txt", ".pptx", ".xlsx"},
    "videos": {".mp4", ".mkv", ".mov", ".avi"},
    "audio": {".mp3", ".wav", ".m4a"},
    "archives": {".zip", ".rar", ".7z"},
    "code": {".py", ".js", ".html", ".css", ".java", ".cpp"},
}


def category_for(path: Path):
    extension = path.suffix.lower()
    for name, extensions in TYPES.items():
        if extension in extensions:
            return name
    return None


def unique_target(target: Path) -> Path:
    """Return a path that does not exist yet, adding _1, _2... if needed."""
    if not target.exists():
        return target
    counter = 1
    while True:
        candidate = target.with_name(f"{target.stem}_{counter}{target.suffix}")
        if not candidate.exists():
            return candidate
        counter += 1


def organize(folder: Path, dry_run: bool = False) -> int:
    moved = 0
    for item in sorted(folder.iterdir()):
        if not item.is_file():
            continue
        category = category_for(item)
        if category is None:
            continue
        target_dir = folder / category
        target = unique_target(target_dir / item.name)
        print(f"{item.name} -> {category}/{target.name}")
        if not dry_run:
            target_dir.mkdir(exist_ok=True)
            shutil.move(str(item), str(target))
        moved += 1
    return moved


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Sort files in a folder into subfolders by type."
    )
    parser.add_argument("folder", nargs="?", default=".")
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="show what would happen without moving any files",
    )
    args = parser.parse_args()
    count = organize(Path(args.folder), dry_run=args.dry_run)
    action = "would be moved" if args.dry_run else "moved"
    print(f"{count} file(s) {action}.")


if __name__ == "__main__":
    main()
