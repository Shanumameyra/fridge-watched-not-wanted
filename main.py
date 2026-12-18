# SPDX-License-Identifier: MIT
"""Smart fridge group-chat line for the fourth 2 AM door opening."""

import os

LINE = (
    "Fourth 2 AM opening, still only staring in my light — "
    "family, the leftover lasagna says it feels watched, not wanted."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
