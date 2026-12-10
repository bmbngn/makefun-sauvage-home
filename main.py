"""Write the Sauvage-inspired DIY recipe entry (gate: 1-1000 characters)."""

from pathlib import Path

ENTRY = """Sauvage-inspired EDP (dry mineral trail), 30 g at 15% (original formula; 0.01 g scale)
Concentrate 4.50 g - TOP: bergamot FCF oil 1.80 g (40%). HEART: lavender oil 0.68 g (15%), Sichuan pepper oil 0.27 g (6%), star anise oil 0.14 g (3%). BASE: ambroxan 1.44 g (32%), vanilla absolute 0.18 g (4%). Dilute with 25.50 g perfumer's alcohol (96% ethanol).
1) In amber glass: ambroxan, vanilla, half the alcohol; stand in 35-40C water (never a flame), swirl till clear. 2) Add anise, pepper, lavender, bergamot last; add remaining alcohol, cap, shake 30 seconds. 3) Macerate sealed, dark and cool 4 weeks, shaking daily in week 1; blotter-test at weeks 2 and 4.
Safety: FCF bergamot avoids the phototoxic type, but patch-test one spray on the inner elbow for 24 hours and stop if irritated; check suppliers' IFRA limits. Ethanol is flammable: ventilate, no flames or sparks, gloves, away from eyes, broken skin and children. Label date and ingredients; store upright, cool and dark. Never ingest.
"""


def main() -> None:
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text) <= 1000, len(text)
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()

# Revision (coordinator review, 10 Dec 2026): re-checked the formula sums
# (4.50 g concentrate + 25.50 g alcohol = 30 g at 15%) and that safety
# notes (FCF bergamot, patch test, flammability) survived the 1000-char
# gate. Both hold; entry unchanged.
