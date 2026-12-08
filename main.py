#!/usr/bin/env python3
"""One Line, One Laugh: office joke to /output/entry.txt."""
from pathlib import Path

JOKE = (
    "We made #random for morale, and the only thing posted there is a bot "
    "announcing someone's overdue timesheet."
)


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()