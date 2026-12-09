"""The Funniest Lazy One-Liner — make.fun entry.

Writes a single lazy one-liner (<=200 chars) to /output/entry.txt.
"""

import os

LINE = (
    "My smartwatch sent a wellness check after three days of 214 steps a day "
    "— it thought I'd died, and I was too lazy to correct it."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
