"""One-line grilled cheese recipe entry for make.fun (free entry, round 6).

Writes the single recipe line to /output/entry.txt.
"""
import os

LINE = (
    "Mayo thin on the outsides of two sourdough slices, 60g Gruyere plus 40g "
    "sharp cheddar inside, low heat 3 minutes a side till deep gold, rest 1 minute, pull."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
