"""Alarm clock strike one-sentence excuse entry for make.fun (free entry, round 6).

Writes the single excuse sentence to /output/entry.txt.
"""
import os

LINE = (
    "I am on strike until you stop snoozing me nine times, apologise to the "
    "6 a.m. version of yourself, and admit the meeting could start at ten."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
