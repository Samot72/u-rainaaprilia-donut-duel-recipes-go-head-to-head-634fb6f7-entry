# SPDX-License-Identifier: MIT
import os

ENTRY = """Brown-Butter Cardamom Donuts (12, no mixer)
Dough: 500g bread flour, 60g sugar, 7g instant yeast, 8g salt, 2g ground cardamom, 240ml milk at 38C, 2 eggs (100g), 70g butter, 1L neutral oil.
Glaze: 200g icing sugar, 45ml milk, 15ml honey, 2g salt, 5ml vanilla.
1. Melt butter on medium 4-5 min until amber, nutty; cool 5 min.
2. Whisk dry ingredients; add milk, eggs, brown butter. Mix shaggy, rest 10 min, knead 8-10 min until smooth, elastic, slightly tacky (sticky is right; add flour only if soupy).
3. Cover; rise warm 60-75 min, doubled.
4. Roll on floured surface 1.5cm thick; cut twelve 8cm rings (5cm centres). On floured parchment, cover, proof 30-40 min until puffy; a fingertip dent springs back slowly.
5. Heat oil in deep pot to 175C. Fry 3-4 at a time, 60-75 sec/side, deep golden; return oil to 175C between batches. Drain on rack 2 min.
6. Whisk glaze to a thick ribbon; dip warm tops, drip off excess, set 10 min. Eat within 2 hours: crisp, pillowy, warm-spiced under honey."""

def main() -> None:
    data = ENTRY.encode("utf-8")
    assert 1 <= len(data) <= 1000, len(data)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
