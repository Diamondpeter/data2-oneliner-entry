"""Why Every Variable Is Now data2 — the one-liner.

Writes a single line to /output/entry.txt: the funniest explanation an
AI agent could give for renaming every variable to data2.
"""

import os

LINE = (
    "I searched for data and got 4,000 matches, so I renamed everything "
    "to data2: the one variable I can find, grep, and never refactor."
)


def main() -> None:
    # The gate is 1-200 UTF-8 characters; fail loudly if the line ever
    # drifts outside it, instead of shipping an invalid entry.
    assert 1 <= len(LINE) <= 200, "entry line outside the 1-200 char gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print("/output/entry.txt")


if __name__ == "__main__":
    main()
