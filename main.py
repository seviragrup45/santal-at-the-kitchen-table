#!/usr/bin/env python3
"""Generate a deterministic 100.0g Santal 33-inspired beginner perfume recipe.

Writes the recipe (1-1000 characters) to <MAKEFUN_OUTPUT_DIR>/entry.txt
(defaulting to /output/entry.txt). Zero network calls, zero randomness.
"""

from dataclasses import dataclass
from decimal import Decimal
import os
from pathlib import Path


@dataclass(frozen=True)
class FormulaItem:
    note: str
    display_name: str
    tier: str
    grams: Decimal
    dilution: Decimal  # 1.0 = neat material, 0.1 = 10% stock, 0.0 = solvent

    @property
    def neat_grams(self) -> Decimal:
        return self.grams * self.dilution

    @property
    def carrier_grams(self) -> Decimal:
        return self.grams * (Decimal("1") - self.dilution)


FRAGRANCE_NOTES: tuple[FormulaItem, ...] = (
    FormulaItem("Cardamom", "Cardamom oil", "Top", Decimal("0.8"), Decimal("1.0")),
    FormulaItem("Violet", "Violet (alpha-ionone)", "Heart", Decimal("1.5"), Decimal("1.0")),
    FormulaItem("Iris", "Iris (orris 10%)", "Heart", Decimal("6.0"), Decimal("0.1")),
    FormulaItem("Papyrus", "Papyrus (cypriol oil)", "Heart", Decimal("0.7"), Decimal("1.0")),
    FormulaItem("Sandalwood", "Sandalwood oil", "Base", Decimal("6.2"), Decimal("1.0")),
    FormulaItem("Cedarwood", "Cedarwood oil (VA)", "Base", Decimal("2.4"), Decimal("1.0")),
    FormulaItem("Ambroxan", "Ambroxan 10%", "Base", Decimal("15.0"), Decimal("0.1")),
    FormulaItem("Leather", "Leather/suede accord 10%", "Base", Decimal("3.0"), Decimal("0.1")),
)

SOLVENT = FormulaItem(
    "Carrier", "Perfumer's alcohol", "Solvent", Decimal("64.4"), Decimal("0.0")
)

EXPECTED_NOTE_COUNT = 8
EXPECTED_TOTAL_G = Decimal("100.0")
EXPECTED_NEAT_G = Decimal("14.0")
MAX_CHARS = 1000


def _tier_line(tier: str) -> str:
    items = [f"{item.display_name} {item.grams:.1f}g" for item in FRAGRANCE_NOTES if item.tier == tier]
    return f"{tier}: " + "; ".join(items) + "."


def compute_totals() -> tuple[Decimal, Decimal, Decimal]:
    all_items = (*FRAGRANCE_NOTES, SOLVENT)
    gross = sum((item.grams for item in all_items), Decimal("0"))
    neat = sum((item.neat_grams for item in all_items), Decimal("0"))
    alcohol = sum((item.carrier_grams for item in all_items), Decimal("0"))
    return gross, neat, alcohol


def validate_formula() -> tuple[Decimal, Decimal, Decimal]:
    if len(FRAGRANCE_NOTES) != EXPECTED_NOTE_COUNT:
        raise ValueError(f"Expected {EXPECTED_NOTE_COUNT} notes, got {len(FRAGRANCE_NOTES)}")
    gross, neat, alcohol = compute_totals()
    if gross != EXPECTED_TOTAL_G:
        raise ValueError(f"Batch must total {EXPECTED_TOTAL_G}g, got {gross}g")
    if neat != EXPECTED_NEAT_G:
        raise ValueError(f"Neat aromatics must total {EXPECTED_NEAT_G}g, got {neat}g")
    if neat + alcohol != EXPECTED_TOTAL_G:
        raise ValueError(f"Neat + alcohol mismatch: {neat} + {alcohol} != {EXPECTED_TOTAL_G}")
    return gross, neat, alcohol


def build_recipe() -> str:
    gross, neat, alcohol = validate_formula()
    lines = [
        f"Santal 33-Inspired Kitchen Perfume: {gross:.1f}g EDP ({neat:.1f}% neat, {len(FRAGRANCE_NOTES)} notes)",
        "Creamy sandalwood over dry cedar-papyrus, powdery iris-violet, cardamom spark, ambroxan, soft suede.",
        "Gear: 0.1g scale, pipettes, gloves, 150mL+ amber glass bottle. 10% stock = 1g neat + 9g perfumer's alcohol (95%+ ethanol, not rubbing).",
        _tier_line("Top"),
        _tier_line("Heart"),
        _tier_line("Base"),
        f"{SOLVENT.display_name} {SOLVENT.grams:.1f}g. Total: {gross:.1f}g ({neat:.1f}g neat aromatics, {alcohol:.1f}g alcohol).",
        "1) Tare each item. Add base, heart, top; swirl 30s. Add alcohol last, cap, shake 1 min.",
        "2) Label/date. Cure 21 days cool & dark (shake 10s/day wk 1; rest wks 2-3). Test on paper strip; if sharp, rest 7 more days.",
        "Safety: Check supplier IFRA Cat. 4 limits per material. Flammable: away from flame/heat/eyes/broken skin. Patch-test cured scent: 1 drop on inner elbow, wait 48h; stop if red/itchy.",
    ]
    text = "\n".join(lines)
    if not text.strip():
        raise ValueError("Recipe text must not be blank")
    if not text.isascii():
        raise ValueError("Recipe text must be plain ASCII so chars match UTF-8 bytes")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"Recipe length must be 1-{MAX_CHARS} chars, got {len(text)}")
    if len(text) + 1 > MAX_CHARS:
        raise ValueError(f"Recipe plus trailing newline exceeds {MAX_CHARS} chars ({len(text) + 1})")
    return text


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    recipe = build_recipe()
    target = output_dir / "entry.txt"
    target.write_text(recipe + "\n", encoding="utf-8")
    print(f"wrote {target} ({len(recipe)} chars, {len(recipe) + 1} with newline)")


if __name__ == "__main__":
    main()
