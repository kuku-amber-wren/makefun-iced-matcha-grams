"""Entry for The Perfect Iced Matcha Latte in Grams.

Revised draft: replaced the vague method with weighed amounts
for one 350 g glass, a whisking step, a layering step, and a
temperature tip, so a first-timer can follow it exactly.
Gate: a short recipe in grams, within 1000 characters.
Writes /output/entry.txt.
"""

import os

MAX_CHARS = 1000
ENTRY = (
    "Iced Matcha Latte (one glass). You need 4 g ceremonial "
    "matcha, 60 g water at 75C, 180 g cold milk, 12 g honey, "
    "and 120 g ice. Sift the matcha into a bowl, add the water, "
    "and whisk in a fast M shape for 20 seconds until foamy "
    "with no clumps. Stir the honey into the milk, fill a glass "
    "with the ice, and pour the milk over it. Pour the matcha "
    "slowly over the back of a spoon so it layers on top, then "
    "stir once before drinking. Tip: keep the water at 75C, "
    "never boiling, and hold the 1-to-15 matcha-to-water ratio; "
    "hotter water turns good matcha bitter, dull, and grey-green."
)


def build_entry() -> str:
    """Return the matcha recipe, unchanged and ready to follow."""
    return ENTRY


def check_entry(entry: str) -> None:
    """Enforce the gate: grams, whisking, layering, and a tip."""
    assert 1 <= len(entry) <= MAX_CHARS, f"entry is {len(entry)} characters"
    for part in ("4 g ceremonial matcha", "whisk", "layers", "Tip:"):
        assert part in entry, f"entry is missing {part}"


def main() -> None:
    entry = build_entry().strip()
    check_entry(entry)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"OK: {len(entry)} chars: {entry}")


if __name__ == "__main__":
    main()
