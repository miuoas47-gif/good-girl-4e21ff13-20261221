#!/usr/bin/env python3
"""Write a short Good Girl-inspired kitchen perfumery recipe to entry.txt.

Only the seven public scent notes from the brief appear as ingredients.
Perfumer's alcohol is the unscented carrier that makes the blend sprayable;
it is labelled as such and is not a scent note. The printed gram lines are
generated from the NOTES table below, so the text can never drift from the
validated quantities.
"""
import os
from pathlib import Path

# (note, grams) in the public note order. The floral heart (tuberose,
# jasmine sambac) leads, the gourmand base (tonka, cacao, vanilla) supports,
# and almond/coffee open. Almond and tonka stay lowest: both are potent and
# commonly limit-restricted, so a beginner formula should not push them.
NOTES = [
    ("Almond", 0.30),
    ("Coffee", 0.50),
    ("Tuberose", 0.80),
    ("Jasmine sambac", 0.90),
    ("Tonka bean", 0.50),
    ("Cacao", 0.50),
    ("Vanilla", 1.00),
]
CARRIER_G = 25.50          # perfumer's alcohol
BATCH_G = 30.00            # total finished perfume
MAX_SCENT_FRACTION = 0.15  # beginner-safe ceiling for the scent load


def note_lines() -> str:
    """Two wrapped lines listing every note with its grams."""
    items = [f"{name} {grams:.2f} g" for name, grams in NOTES]
    return "; ".join(items[:4]) + ";\n" + "; ".join(items[4:]) + "."


def build_recipe() -> str:
    return f"""\
Good Girl-Inspired Kitchen Perfume (30 g, ~15%)
Inspired-by only; not affiliated. Use cosmetic-grade aroma materials, not kitchen extracts.
Scent notes only:
{note_lines()}
Carrier (not a scent note): perfumer's alcohol {CARRIER_G:.2f} g.
Mix: In a ventilated spot, with gloves, a 0.01 g scale and clean glass bottle, weigh vanilla, tonka and cacao; stir in tuberose and jasmine sambac, then almond and coffee. Add alcohol slowly, cap, shake 1 minute, label and date it.
Macerate/cure: Store dark and cool 14 days, shaking daily the first week, then rest 7 more days (21 total). Test on a blotter before skin; shake gently before spraying.
Safety: Obey each supplier's IFRA/skin limit if lower than this recipe. Patch-test a drop on the inner elbow, wait 24-48 hours, stop if irritated. Avoid eyes and broken skin; do not ingest. Flammable: keep from flame, heat and children.
"""


def validate(text: str) -> None:
    scent_g = sum(grams for _, grams in NOTES)
    assert abs(scent_g + CARRIER_G - BATCH_G) < 1e-9, "batch must total 30 g"
    assert scent_g / BATCH_G <= MAX_SCENT_FRACTION + 1e-9, "scent load too high"
    assert all(0 < grams <= 1.00 for _, grams in NOTES), "implausible note grams"
    assert 850 <= len(text) <= 1000, f"recipe length {len(text)} out of range"
    for name, grams in NOTES:
        assert text.count(f"{name} {grams:.2f} g") == 1, f"grams for {name}"
    assert f"perfumer's alcohol {CARRIER_G:.2f} g" in text
    for required in ("Mix:", "Macerate/cure:", "21 total", "Patch-test",
                     "24-48 hours", "do not ingest", "flame", "IFRA"):
        assert required in text, f"missing required element: {required}"


def main() -> int:
    recipe = build_recipe()
    validate(recipe)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(recipe, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
