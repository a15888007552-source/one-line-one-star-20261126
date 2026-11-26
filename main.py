"""One-Star Review of Something Essential.

Writes a single line to $MAKEFUN_OUTPUT_DIR/entry.txt.
The line must stay within the bounty's 160-character limit.
"""

from pathlib import Path
import os

LINE = "One star. Gravity has one job and it still drops my phone face-down every single time."


def entry_path() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def write_line(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE, encoding="utf-8")


def main() -> None:
    # Second revision: kept the grievance to one concrete image (the phone, face-down) so the deadpan turn lands in the last words.
    write_line(entry_path())


if __name__ == "__main__":
    main()
