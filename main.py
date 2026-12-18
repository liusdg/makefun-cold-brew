#!/usr/bin/env python3
"""Entry: The 3-Minute Barista Cold Brew Concentrate Formula.

Writes one short cold brew concentrate recipe to /output/entry.txt.
"""
import os

LINE = (
    "100g coarse coffee + 700g cold water; stir, steep 12h, strain. "
    "Dilute 1:1 over ice. Secret: grind coarse and never press the filter—"
    "fine grounds and squeezing turn it bitter."
)

OUTPUT_FILE = "entry.txt"


def compose_line():
    """Return the cold brew concentrate recipe as one clean string."""
    return LINE.strip()


def char_count():
    """Expose the length so the 180-character cap can be checked locally."""
    return len(compose_line())


def recipe_grams():
    """Split the recipe into its coffee and water gram amounts."""
    coffee, rest = LINE.split("g coarse coffee + ", 1)
    water = rest.split("g cold water", 1)[0]
    return int(coffee), int(water)


def dilution_parts():
    """Return the concentrate-to-water dilution ratio as a pair."""
    return 1, 1


def main():
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, OUTPUT_FILE), "w", encoding="utf-8") as handle:
        handle.write(compose_line())


if __name__ == "__main__":
    main()
