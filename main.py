"""One-line grilled cheese recipe entry: writes the single line to /output/entry.txt."""
import os

LINE = (
    "Spread mayo thin on the outsides of two sourdough slices, fill with 60g Gruyere "
    "and 40g sharp cheddar, cook on low 3 minutes a side till deep gold, rest 1 minute, pull."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
