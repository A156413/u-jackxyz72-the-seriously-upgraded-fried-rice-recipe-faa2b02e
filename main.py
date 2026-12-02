#!/usr/bin/env python3
"""The Seriously Upgraded Fried Rice Recipe — make.fun entry.

Writes one complete fried rice recipe to /output/entry.txt:
exact sauce, protein, vegetable, egg and aromatic amounts,
step-by-step cooking with times and heat levels, two variations,
and three tips for grains that stay separate, smoky and never soggy.
"""

import os

RECIPE = """GOLDEN WOK FRIED RICE (serves 2)

RICE: 2 cups cold day-old jasmine rice, loosened.
SAUCE: 1 tbsp light soy, 1 tsp dark soy, 1 tsp oyster sauce, 1/2 tsp sugar, 1 tsp Shaoxing, 1 tsp chilli crisp, 1/2 tsp sesame oil, white pepper.
PROTEIN: 150g char siu, diced 1cm.
VEG: 80g peas+carrots, 3 spring onions.
EGG: 2, beaten, pinch of salt.
AROMATICS: 3 garlic cloves minced, 1 tsp ginger, 1 tbsp oil + 1 tsp lard.

1. HIGH: wok smoking 2 min; oil+lard, swirl 10 sec.
2. Egg in, scramble into ribbons 30 sec, remove.
3. Garlic+ginger 15 sec; pork 1 min till edges char.
4. Rice in, press flat, rest 20 sec, toss 2 min HIGH. Sauce round the wok edge, toss 1 min.
5. Veg 1 min; egg+onions back, toss 30 sec. Off heat, sesame oil.

VARIATIONS: (1) Kimchi-bacon: 100g bacon + 100g kimchi, skip sugar. (2) Crab: 80g crab + extra yolk, chives.

TIPS: (1) Cold day-old rice only — fresh rice clumps. (2) Sauce on the hot wok edge, never on the rice. (3) Don't crowd the wok — cook in two batches if doubling."""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(RECIPE) <= 1000, f"recipe is {len(RECIPE)} chars, must be 1-1000"
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
