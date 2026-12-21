#!/usr/bin/env python3
"""Good Girl-inspired kitchen perfumery recipe (make.fun bounty entry).

Writes one recipe of at most 1000 characters to /output/entry.txt.
Falls back to ./output/entry.txt when /output is not writable (local runs).
"""

import os

RECIPE = """Good Girl, Inspired — 50 g kitchen perfume (15% scent, inspired-by only)

Use cosmetic-grade perfume oils, never food flavourings or bitter-almond oil. On a 0.1 g scale, weigh into a clean beaker:
Top: sweet almond 0.7 g, coffee 0.6 g.
Heart: tuberose 1.7 g, jasmine sambac 1.8 g.
Base: tonka bean 0.9 g, cacao 0.8 g, vanilla 1.0 g.
Scent total 7.5 g, plus perfumer's alcohol 42.5 g = 50.0 g batch.

Mix base first, then heart, almond and coffee last so the top stays bright. Stir 1 minute, add alcohol slowly, stir again, funnel into a dark spray bottle, cap and date-label it. Keep from flame.

Maceration/curing: rest 4 weeks in a cool dark cupboard, shaking gently daily in week 1, then weekly. Coffee softens as florals bloom over the sweet base. Sniff a paper strip at week 2, wear after week 4; never judge day 1.

Patch test first: one spray on the inner elbow, wait 24 hours; skip it if redness, itching or burning appears. Avoid eyes/broken skin; follow any lower supplier limit."""

MAX_CHARS = 1000


def main() -> None:
    assert 1 <= len(RECIPE) <= MAX_CHARS, len(RECIPE)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(RECIPE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(RECIPE)
    print(RECIPE)
    print(f"\n[{len(RECIPE)} characters -> {path}]")


if __name__ == "__main__":
    main()
