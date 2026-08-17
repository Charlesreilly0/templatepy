import re
import sys

PATTERN = re.compile(r"^(feat|fix|chore|docs|refactor|test)(!)?: .+$")


def main() -> int:
    """Validate the commit message file against the project's format."""
    path = sys.argv[1]
    with open(path) as f:
        lines = [line for line in f.read().splitlines() if line.strip()]

    if len(lines) != 1:
        print("Commit message must be a single line.")
        return 1

    if not PATTERN.match(lines[0]):
        print(
            "Commit message must match "
            "'<type>[!]: <description>', "
            "e.g. 'feat: add login form' or 'feat!: drop v1 api'.\n"
            "Allowed types: feat, fix, chore, docs, refactor, test."
        )
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
