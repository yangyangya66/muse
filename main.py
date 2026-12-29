"""Writes one line to /output/entry.txt."""
import os

LINE = (
    '"Blue in Green" - Bill Evans leaves a chord hanging like a held breath, '
    "and I press replay before it ever lands, every single night."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
