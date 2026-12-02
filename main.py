#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes a single original text message from a houseplant to its owner
after a week without water, to /output/entry.txt.

Deterministic, stdlib only, no network.
"""

import os

LINE = "You watered the succulent twice this week and forgot the plant that actually likes you."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
