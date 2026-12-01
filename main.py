"""Sell Ice to a Penguin in One Line — make.fun entry (program/v1).

Writes the single pitch line (107 characters) to /output/entry.txt,
exactly as written below: no trailing newline, UTF-8. Python 3.13,
standard library only.
"""

from pathlib import Path

ENTRY = (
    "Your chicks slide down the berg for free. "
    "Buy this ice cube, pave their run, and charge two pebbles a ride."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
