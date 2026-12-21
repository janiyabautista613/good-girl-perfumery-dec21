#!/usr/bin/env python3
"""Checks for the Good Girl-inspired recipe entry. Run: python3 test_recipe.py"""

import re

from main import RECIPE

NOTES = {
    "almond": 0.7,
    "coffee": 0.6,
    "tuberose": 1.7,
    "jasmine sambac": 1.8,
    "tonka bean": 0.9,
    "cacao": 0.8,
    "vanilla": 1.0,
}


def main() -> None:
    text = RECIPE
    lower = text.lower()
    assert 1 <= len(text) <= 1000, f"length {len(text)}"
    assert text.strip(), "not only whitespace"
    text.encode("utf-8")  # UTF-8 encodable

    for note, grams in NOTES.items():
        assert note in lower, f"missing note {note}"
        assert f"{note} {grams:.1f} g" in lower, f"missing grams for {note}"

    scent = sum(NOTES.values())
    assert abs(scent - 7.5) < 1e-9, scent
    assert abs(scent + 42.5 - 50.0) < 1e-9
    assert abs(scent / 50.0 - 0.15) < 1e-9  # 15% scent load
    for token in ("7.5 g", "42.5 g", "50.0 g", "15%"):
        assert token in text, token

    # Floral heart is the largest share; coffee stays a supporting top note.
    assert NOTES["jasmine sambac"] + NOTES["tuberose"] > scent * 0.4
    assert NOTES["coffee"] < NOTES["jasmine sambac"]

    for phrase in (
        "maceration",
        "curing",
        "4 weeks",
        "patch test",
        "24 hours",
        "perfumer's alcohol",
        "flame",
    ):
        assert phrase in lower, phrase

    # Every gram figure in the text is a plain weighable number.
    figures = re.findall(r"(\d+\.\d+) g", text)
    # 7 notes + scent total + alcohol + batch total + the 0.1 g scale.
    assert len(figures) == 11, figures

    print(f"OK: {len(text)} characters, {len(text.encode('utf-8'))} bytes, "
          f"7 notes, scent {scent:.1f} g + 42.5 g alcohol = 50.0 g (15%)")


if __name__ == "__main__":
    main()
