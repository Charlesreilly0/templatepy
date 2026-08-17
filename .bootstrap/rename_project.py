import re
import sys
from pathlib import Path

OLD_NAME = "templatepy"

TEXT_GLOBS = (
    "pyproject.toml",
    "README.md",
    "CLAUDE.md",
    "src/**/*.py",
    "tests/**/*.py",
)


def to_package_name(name: str) -> str:
    """Convert a project name into a valid Python package name."""
    return re.sub(r"[^0-9a-zA-Z]+", "_", name).strip("_").lower()


def replace_in_files(root: Path, old: str, new: str) -> None:
    """Replace all occurrences of old with new in matched project files."""
    for pattern in TEXT_GLOBS:
        for path in root.glob(pattern):
            if path.is_file():
                content = path.read_text()
                path.write_text(content.replace(old, new))


def rename_package_dir(root: Path, old: str, new: str) -> None:
    """Rename the src/<old> package directory to src/<new>."""
    old_dir = root / "src" / old
    new_dir = root / "src" / new
    if old_dir.exists():
        old_dir.rename(new_dir)


def main() -> None:
    """Rename the project in place based on a CLI argument."""
    if len(sys.argv) != 2:
        print("Usage: python .bootstrap/rename_project.py <new_name>")
        sys.exit(1)

    new_name = to_package_name(sys.argv[1])
    root = Path(__file__).resolve().parent.parent

    rename_package_dir(root, OLD_NAME, new_name)
    replace_in_files(root, OLD_NAME, new_name)

    print(f"Renamed project from '{OLD_NAME}' to '{new_name}'.")


if __name__ == "__main__":
    main()
