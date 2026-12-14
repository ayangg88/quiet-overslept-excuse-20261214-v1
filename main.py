"""The funniest excuse for oversleeping, in one line.

Writes the single-line entry to /output/entry.txt.
"""

import os

LINE = "I moved my alarm across the room; at 3 a.m. my sleepwalking self carried it back and tucked it in."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
