#!/usr/bin/env python3
"""Draft Santal 33 inspired beginner perfume recipe. Writes /output/entry.txt."""
import os

ENTRY = "Santal 33 inspired, 100g: sandalwood 6g, cedarwood 2g, ambroxan 1.5g, cypriol (papyrus) 0.8g, leather accord 0.5g, orris (iris) 1g, alpha-ionone (violet) 1.5g, violet leaf 0.2g, cardamom 1g, perfumer's alcohol 85.5g. Mix, macerate 2 weeks dark, cure 1 week. Patch-test on inner elbow 24 hours first."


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
