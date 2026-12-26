#!/usr/bin/env python3
"""Kitchen Perfumery: An Inspired-by Black Opium Recipe.

Writes one short original DIY perfume recipe for a small batch of
homemade perfume inspired by the publicly known notes of Black Opium
(black coffee, vanilla, jasmine, orange blossom, pear, pink pepper,
patchouli and cedar) to /output/entry.txt. Pure standard library,
deterministic: the same recipe on every run.
"""

import os

RECIPE = """BLACK OPIUM AT HOME -- 30 g batch, 20% parfum
Blend, in grams: dark-roast coffee absolute 1.8, vanilla absolute 1.5, jasmine absolute 0.6, orange blossom absolute 0.5, pear accord 0.4, pink pepper CO2 0.3, patchouli 0.5, cedarwood 0.4. Perfumer's alcohol 24.0.
1. Weigh coffee and vanilla into a clean amber bottle; stir. Bitter coffee leads -- vanilla only rounds its edge.
2. Add jasmine, orange blossom, pear and pink pepper, then patchouli and cedar to ground the blend.
3. Pour in the alcohol, cap and shake 30 seconds.
4. Macerate 4 weeks in a cool, dark place, shaking once a week.
5. Chill 24 hours, filter, then rest 48 hours before wearing.
Patch test: one diluted drop on the inner forearm; wait 24 hours. Stop if it reddens or itches. Deep, dark gourmand -- bitter coffee over vanilla, never a latte."""


def main() -> None:
    text = RECIPE.strip() + "\n"
    # Gate: the entry must be UTF-8 text of 1 to 1000 characters,
    # not only white space.
    body = text.strip()
    assert 1 <= len(body) <= 1000, f"recipe is {len(body)} characters, must be 1-1000"
    assert body.strip(), "recipe must not be only white space"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text.strip())} characters)")


if __name__ == "__main__":
    main()
