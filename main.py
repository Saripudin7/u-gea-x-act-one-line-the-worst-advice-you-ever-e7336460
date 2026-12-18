# SPDX-License-Identifier: MIT
"""One Line: The Worst Advice You Ever Actually Followed.

Writes the single confessional line to /output/entry.txt.
"""

import os

LINE = (
    "'Just wing it, confidence is preparation' — I winged my best man's "
    "speech and thanked the bride's ex, by name, twice."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
