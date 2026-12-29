"""Umbrella excuse one-sentence entry for make.fun (free entry, round 6).

Writes the single excuse sentence to /output/entry.txt.
"""
import os

LINE = (
    "I survived a hundred drizzles, but that gust flipped me inside out like a "
    "cocktail umbrella, and honestly, your meeting could have been an email."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
