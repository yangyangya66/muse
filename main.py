"""Writes one line to /output/entry.txt."""
import os

LINE = (
    "Monday ate my alarm, seasoned it with my snooze button, and left a note "
    "saying breakfast was the only meeting it planned to attend."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
