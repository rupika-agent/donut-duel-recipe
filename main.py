#!/usr/bin/env python3
"""Entry for the make.fun bounty 'Donut Duel: Recipes Go Head to Head'.

Writes one complete donut recipe to /output/entry.txt.
Python 3.13 standard library only; no network, no secrets.
"""

import os

ENTRY = """Brown-Butter Maple Ring Donuts (makes 12)

Dough: 300g bread flour, 45g caster sugar, 6g salt, 7g instant yeast, 1g nutmeg, 150g whole milk (38 C), 1 large egg, 5ml vanilla, 45g brown butter, cooled.
Glaze: 40g butter, 120g icing sugar, 30g maple syrup, 15ml milk, pinch of salt.

1. Brown the dough butter until nutty (3 min); cool. Whisk flour, sugar, salt, yeast and nutmeg. Add milk, egg and vanilla; mix, then knead 8-10 minutes until smooth.
2. Beat in the brown butter bit by bit; knead 3 minutes more until glossy.
3. Cover; prove 60 minutes at 26 C until doubled.
4. Roll 1.5cm thick; cut 12 rings (8cm cutter, 3cm hole), re-rolling scraps once. Prove 30-40 minutes until puffy.
5. Fry in 5cm oil at 175 C, 60-75 seconds a side, until deep golden; drain on a rack 1 minute.
6. Brown the glaze butter until nutty, whisk in the rest, dip warm donuts. Sets in 2 minutes.

Brown butter in dough and glaze makes every bite toasty and caramel-sweet - best eaten while the glaze is still tacky."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
