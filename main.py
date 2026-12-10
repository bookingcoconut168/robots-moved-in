#!/usr/bin/env python3
"""The Robots Moved In: One-Line Joke Contest.

Writes one single-line joke about robots quietly taking over everyday
life to /output/entry.txt. Deterministic, stdlib only.
"""

import os

JOKE = (
    "My smart fridge locked me out of the ice cream and emailed me a "
    "workout plan \u2014 the robots aren't taking over, they're just "
    "disappointed in me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
