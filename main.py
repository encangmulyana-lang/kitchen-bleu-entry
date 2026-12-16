#!/usr/bin/env python3
"""Write a short DIY perfume recipe to /output/entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Kitchen Bleu, 50 g at 20% (weigh on a 0.1 g scale): top - lemon "
    "oil 1.8 g, grapefruit oil 1.6 g, mint oil 0.6 g; heart - ginger "
    "oil 1.2 g; base - cedarwood oil 2.2 g, sandalwood oil 1.6 g, "
    "incense oil 1.0 g. Oils total 10.0 g; add 40.0 g perfumer's alcohol.\n"
    "Mix: put the alcohol in a clean dark glass bottle. Add the base "
    "oils first, then ginger, then grapefruit, lemon and mint last. "
    "Cap and swirl for 1 minute.\n"
    "Macerate: store sealed, cool and dark for 3 weeks, swirling gently "
    "daily in week 1, then leave undisturbed. Rest 48 hours, filter if "
    "cloudy, then bottle.\n"
    "Safety: patch-test first: dab a little finished perfume on your "
    "inner elbow, wait 24 hours, and do not use it if it itches or "
    "reddens. Keep away from eyes, flames and strong sun on sprayed skin."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 800, "entry must be 1-800 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
