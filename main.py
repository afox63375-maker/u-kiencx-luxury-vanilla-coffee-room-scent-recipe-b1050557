#!/usr/bin/env python3
"""Write a luxury vanilla-coffee room scent recipe to entry.txt.

Standard library only. Deterministic: the same text on every run.
The recipe is a water-based simmer pot made from ordinary kitchen
ingredients -- room scent only, never for skin.
"""

import os

TITLE = "Vanilla-Coffee Ember Simmer"

INGREDIENTS = (
    "Ingredients: 600 ml water; 30 g coffee beans, cracked; "
    "2 vanilla pods (6 g), split, seeds scraped; 8 g cocoa nibs; "
    "2 g dried orange peel; 1 g cinnamon; 3 g brown sugar; "
    "1 black-tea bag (2 g)."
)

STEPS = (
    "1. Toast coffee and cocoa in a dry pan 2 minutes until glossy, "
    "not burnt.\n"
    "2. Add water, vanilla pods and seeds, peel, cinnamon, sugar. "
    "Heat to 85°C, below boiling.\n"
    "3. Simmer 20 minutes, adding 100 ml hot water at minute 10. "
    "Steep tea bag the final 3 minutes, then remove.\n"
    "4. Pour into a heatproof bowl; set in room away from skin, "
    "children, pets and flames. Reheat once next day, then discard."
)

SCENT = (
    "Scent: warm espresso softened by creamy vanilla, dark cocoa, "
    "a whisper of orange-cinnamon -- a luxury café at dusk, "
    "balanced, never bitter or too sweet."
)


def build_recipe() -> str:
    """Assemble the entry text from its parts."""
    text = "\n".join([TITLE, INGREDIENTS, STEPS, SCENT]) + "\n"
    assert 1 <= len(text) <= 800, f"recipe length {len(text)} out of range"
    assert text.strip(), "recipe must not be only whitespace"
    return text


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(build_recipe())


if __name__ == "__main__":
    main()
