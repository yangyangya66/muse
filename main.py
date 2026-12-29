"""Writes one sentence to /output/entry.txt."""
import os

LINE = (
    "We locked ourselves inside for one quiet evening on the warm hallway "
    "hook, and honestly, the spare key under the mat started it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
