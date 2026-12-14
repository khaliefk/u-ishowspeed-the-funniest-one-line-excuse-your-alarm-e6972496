#!/usr/bin/env python3
"""Write one funny line: the alarm clock's excuse for not waking its owner."""

import os

LINE = (
    "I rang at 7:00, you hit snooze nine times and spooned me on the tenth. "
    "Waking you after that would've ruined our first date."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
