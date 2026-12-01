#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe.

Writes one single-line donut recipe for 1 kg of high-protein flour to
/output/entry.txt.

The recipe is a fixed constant, so every run writes byte-identical output:
no randomness, no clock, no network, no environment input. Python 3.12,
standard library only.

Recipe proportions (baker's percentages on 1000 g flour): instant yeast
11 g (1.1%), sugar 120 g (12%), salt 15 g (1.5%), butter 80 g (8%),
eggs 100 g + milk 450 ml = about 55% hydration, right for a soft,
well-risen donut from strong flour.
"""

import hashlib
import os
import sys

ENTRY = (
    "Golden 1-kg Donut Recipe — high-protein flour. "
    "Dough: 1000 g high-protein flour, 11 g instant yeast, 120 g sugar, "
    "15 g salt, 2 large eggs (100 g), 450 ml warm milk (35°C), 80 g soft "
    "butter, 1 tsp vanilla. "
    "Mix flour, yeast, sugar and salt; add eggs, milk and vanilla; knead "
    "8 min, add butter, knead 7 min more until smooth and elastic "
    "(windowpane test). Rest 10 min. "
    "Proof 60 min at 28°C until doubled. Roll 1.5 cm thick, cut 8-cm "
    "rings, proof 30 min until puffy. "
    "Fry at 175°C, 60-90 sec per side until deep golden. Drain on a wire "
    "rack. "
    "Toppings: (1) vanilla glaze — 150 g icing sugar, 3 tbsp milk, "
    "1 tsp vanilla; (2) cinnamon sugar — 100 g sugar, 2 tsp cinnamon, "
    "brushed with melted butter. "
    "Tips: (1) hold oil at 170-180°C so donuts cook through without "
    "soaking up grease; (2) proof until a gentle poke springs back "
    "slowly — never rush the rise; (3) glaze while just warm and cool "
    "on a rack, never stacked, so donuts stay soft."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 1000


def validate(text):
    """Check the entry against the gate: 1-1000 chars, one line, not blank."""
    if not text.strip():
        return "entry is empty or only whitespace"
    if len(text) > MAX_CHARS:
        return "entry is %d characters; the gate allows at most %d" % (
            len(text),
            MAX_CHARS,
        )
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    return None


def main():
    error = validate(ENTRY)
    if error is not None:
        print("invalid entry: " + error, file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != ENTRY:
        print("verification failed: file on disk differs from ENTRY",
              file=sys.stderr)
        return 1
    digest = hashlib.sha256(written.encode("utf-8")).hexdigest()
    print("wrote %d characters to %s (sha256 %s)"
          % (len(ENTRY), OUTPUT_PATH, digest))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
