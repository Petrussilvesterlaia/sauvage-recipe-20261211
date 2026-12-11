#!/usr/bin/env python3
"""Write one short inspired-by DIY fragrance recipe to the output file."""

import os
from pathlib import Path

RECIPE = """Sauvage-inspired DIY, original (10 g concentrate). Weigh to 0.01 g.
Top: Calabrian bergamot FCF oil 3.00 g. Heart: lavender oil 2.00 g, Sichuan pepper oil 0.60 g, star anise oil 0.30 g. Base: ambroxan crystals 1.50 g, vanillin 0.30 g, DPG 2.30 g.
1) Warm DPG in a sealed jar in 35-40C water; stir in ambroxan and vanillin until clear, then cool.
2) Add star anise, Sichuan pepper, lavender; swirl 1 min. Add bergamot last, swirl: bright citrus over peppered lavender on a dry ambroxan-vanilla base.
3) Seal in amber glass; macerate 7 days cool/dark, shake gently daily.
4) Dilute 1.50 g concentrate + 8.50 g perfumer's alcohol (96% ethanol) = 10 g, 15% parfum. Rest 14 days cool/dark, shake daily week 1; chill 2 h, coffee-filter only if cloudy. Bottle, label date.
Safety: ventilate, gloves/eye protection, no flame/sparks (ethanol flammable). FCF bergamot lowers phototoxic risk. Patch-test diluted spray on inner elbow 24-48 h; stop if irritated. Store upright, cool, dark, from children/heat.
"""


def output_dir() -> Path:
    override = os.environ.get("ENTRY_OUTPUT_DIR")
    return Path(override) if override else Path("/output")


def main() -> None:
    text = RECIPE.strip() + "\n"
    if not text.strip():
        raise ValueError("recipe text is empty")
    if len(text) > 1000:
        raise ValueError(f"recipe is {len(text)} characters; limit is 1000")
    bad = [ch for ch in text if ord(ch) < 32 and ch not in "\n\t"]
    if bad:
        raise ValueError("recipe contains control characters")
    # The six public notes must all be named, or the entry misses the brief.
    for note in ("bergamot", "Sichuan pepper", "lavender",
                 "star anise", "ambroxan", "vanillin"):
        if note not in text:
            raise ValueError(f"recipe is missing note: {note}")
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(text, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
