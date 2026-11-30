"""Sort files in a folder into subfolders by type."""
import shutil
import sys
from pathlib import Path

TYPES = {
    "images": {".jpg", ".jpeg", ".png", ".gif", ".webp"},
    "documents": {".pdf", ".docx", ".txt", ".pptx", ".xlsx"},
    "videos": {".mp4", ".mkv", ".mov", ".avi"},
    "audio": {".mp3", ".wav", ".m4a"},
    "archives": {".zip", ".rar", ".7z"},
    "code": {".py", ".js", ".html", ".css", ".java", ".cpp"},
}


def organize(folder: Path) -> None:
    for item in folder.iterdir():
        if not item.is_file():
            continue
        for name, exts in TYPES.items():
            if item.suffix.lower() in exts:
                target = folder / name
                target.mkdir(exist_ok=True)
                shutil.move(str(item), str(target / item.name))
                print(f"{item.name} -> {name}/")
                break


if __name__ == "__main__":
    organize(Path(sys.argv[1] if len(sys.argv) > 1 else "."))
