#!/usr/bin/env python3
"""Write the pillow's one-line complaint to /output/entry.txt."""

import os

LINE = (
    "You flip me for the cool side, punch me flat at 3am, drool "
    "a small lake through my case, then tell everyone I'm not "
    "supportive."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
