#!/usr/bin/env python3
"""Write one line: the funniest excuse for being late.

The program writes exactly one line of UTF-8 text to /output/entry.txt.
"""

import os


def main():
    # The gate allows one line of 1 to 120 characters, so the excuse
    # is a single line ending in exactly one newline.
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write("My alarm rang at 6:30, but the snooze button counter-offered nine minutes and a blanket, and it had the better lawyer.\n")


if __name__ == "__main__":
    main()
