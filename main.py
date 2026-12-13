#!/usr/bin/env python3
"""Write a one-line bathroom-mirror note to /output/entry.txt."""

import os

LINE = (
    "Morning, gorgeous — toothpaste chin, bedhead at full volume. "
    "Wipe, sip coffee, go be someone's good day. "
    "P.S. love you, even before coffee."
)


def main() -> None:
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        output_path = os.path.join(output_dir, "entry.txt")
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        # Fallback for local runs without write access to /output.
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
