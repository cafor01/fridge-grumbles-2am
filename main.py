"""Write a refrigerator's one-line complaint for the make.fun bounty."""

import os
from pathlib import Path


LINE = (
    "2 AM. Stop telling me you're a private person. "
    "You've taped your colonoscopy instructions to my face."
)


def write_entry(line: str, output_dir: Path) -> None:
    """Validate the complaint before creating its directory or writing it."""
    if not line.strip() or line.splitlines() != [line] or len(line) > 139:
        raise ValueError(
            "The complaint must be one non-empty line of at most 139 characters."
        )

    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8", newline="\n")


def main() -> None:
    write_entry(LINE, Path(os.environ.get("OUTPUT_DIR", "/output")))


if __name__ == "__main__":
    main()
