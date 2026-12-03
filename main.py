#!/usr/bin/env python3
"""Fridge Raid Breakfast: writes one 10-minute, high-protein student
breakfast recipe to /output/entry.txt (MAKEFUN_OUTPUT_DIR/entry.txt).

Stdlib only, deterministic, offline. No input data is needed.
"""
import os

RECIPE = """Golden Fridge-Raid Egg & Oat Scramble
Serves 1 - 10 minutes - one pan, one hob - about 28 g protein

Ingredients
- 2 eggs
- 40 g rolled oats
- 100 g frozen mixed veg
- 30 g grated cheddar
- 1 tbsp butter or oil
- Salt, pepper and a pinch of chilli flakes
- 1 slice of bread, to mop up

Method
1. Melt the butter in a small pan over medium heat. Tip in the frozen veg and fry for 2 minutes, until thawed and sizzling.
2. Crack in the eggs, scatter over the oats and cheddar, and season well.
3. Stir slowly for 2-3 minutes, scraping up the golden bits, until the eggs are just set and the oats turn soft and crisp at the edges.
4. Take off the heat, shower with chilli flakes, and eat straight from the pan with the bread.

Protein: about 28 g per serving - eggs 12 g, cheddar 8 g, oats 5 g, bread 3 g.
Tip: no cheddar? A spoonful of yogurt on top does the same creamy job.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"wrote {path} ({len(RECIPE)} chars)")


if __name__ == "__main__":
    main()
