#!/usr/bin/env python3
"""Write one unsent text message to /output/entry.txt."""

import os

ENTRY = (
    "Jake, I saw your truck outside the Kroger on 5th tonight and sat in "
    "my car for ten minutes working up the nerve to say sorry I never "
    "called you back, but you came out with a girl in your hoodie, so I "
    "just drove home."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
