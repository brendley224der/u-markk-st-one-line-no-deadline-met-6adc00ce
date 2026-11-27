"""One Line, No Deadline Met — make.fun entry.

Writes a single-line joke giving an excuse for a missed deadline to
/output/entry.txt. Pure Python standard library, deterministic: the same
line is written on every run.
"""

import os

LINE = (
    "My Wi-Fi died an hour before the deadline, my laptop died in "
    "solidarity, and honestly, I respected the loyalty too much to work "
    "around it."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 200, f"line must be 1-200 chars, got {len(line)}"
    assert "\n" not in line, "entry must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
