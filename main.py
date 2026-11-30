#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe.

Writes one complete donut recipe for 1 kg of high-protein flour to
/output/entry.txt. Deterministic, no network, no inputs.
"""

import os

RECIPE = """High-Protein Donuts — 1 kg Flour

Dough: 1,000 g high-protein flour, 12 g instant yeast, 100 g sugar, 3 eggs (about 150 g), 480 ml warm milk (35 C), 80 g soft butter, 12 g fine salt.

1. Mix flour, yeast, sugar, salt. Add eggs and warm milk; stir into a shaggy dough.
2. Knead 10 minutes until smooth; add butter, knead 5 more minutes until elastic and glossy.
3. First proof: cover and rest 60-90 minutes at 28 C until doubled in size.
4. Roll 1.5 cm thick, cut rings, rest 30-45 minutes until puffy (poke test: dent springs back slowly).
5. Fry in oil at 175 C, 60-90 seconds per side until golden. Drain on a rack, not paper.

Toppings:
- Vanilla glaze: 200 g icing sugar + 3 tbsp milk + 1 tsp vanilla; dip while warm.
- Cinnamon sugar: toss warm donuts in 100 g sugar + 2 tsp cinnamon.

Tips: 1) Keep oil at 175 C — cooler oil soaks in and makes donuts greasy. 2) Never skip the second proof; under-proofed donuts never rise fully. 3) Keep cooled donuts sealed; they stay soft for 2 days.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
