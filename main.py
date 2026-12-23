#!/usr/bin/env python3
"""Santal 33 at the Kitchen Table: A Beginner's Perfume Recipe. Writes the recipe (1-1000 characters) to /output/entry.txt. Deterministic, no network."""
import os

ENTRY = "Santal 33, Inspired: 100g Batch, About 12% Oils, 3-Week Cure\nCreamy sandalwood leads; powdery iris-violet, dry cedar-papyrus, leather whisper.\nUse a 0.1g scale, glass bottle, gloves. 10% stock = 1g material + 9g perfumer's alcohol; obey each supplier's IFRA limit.\nTop: cardamom oil 0.8g; violet leaf 10% stock 1.2g.\nHeart: orris (iris) 10% stock 6.0g; alpha-ionone (violet) 1.5g.\nBase: sandalwood oil 5.5g; cedarwood 1.8g; ambroxan 1.2g; cypriol (papyrus) 0.7g; leather accord 10% stock 1.0g.\nPerfumer's alcohol 80.3g. Total: 100.0g.\n1) Add base, heart, then top; swirl 30 seconds. Add alcohol last, cap, shake 1 minute until ambroxan dissolves.\n2) Label/date. Macerate 14 days dark, shake 10 seconds daily in week 1. Rest 7 days (3 weeks total); test on paper.\nToo sharp? Rest 7 more days. Too soft? Next batch +0.3g sandalwood, -0.3g alcohol.\nWARNING: flammable; keep from flame, eyes, broken skin. Patch-test first: 1 drop on inner elbow, wait 48 hours; stop if red or itchy."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert text and not text.isspace(), "entry must not be blank"
    assert 1 <= len(text) <= 1000, f"entry must be 1-1000 characters, got {len(text)}"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
