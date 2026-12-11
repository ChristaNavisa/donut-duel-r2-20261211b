from pathlib import Path

ENTRY = """Salted-Honey Tangzhong Milk Donuts (12)
Tangzhong: whisk 25g bread flour + 125g whole milk; cook, stirring, to 65C/149F, a thick glossy paste. Cool to 35C/95F; hotter kills yeast.
Dough: 375g bread flour, 50g sugar, 7g instant yeast, 6g fine salt, 1 egg (50g), 120g milk at 35C, all the tangzhong. Mix 3 min, knead in 45g soft butter gradually, then knead 8-10 min to a smooth windowpane. Cover; proof 60-75 min at 24-26C until doubled.
Roll 12mm thick on floured parchment; cut 12 rings (8cm, 3cm hole). Rest scraps 10 min, re-roll once. Proof covered 35-45 min until puffy; a fingertip dent should spring back slowly.
Heat 1L neutral oil in a heavy pot to 175C/350F (thermometer). Fry 3-4 at a time, 60-75 sec per side, deep golden, holding oil at 170-180C. A pale middle ring means the proof was right. Drain on a rack 2 min.
Glaze: whisk 180g icing sugar, 45g honey, 30-40g warm milk, 3g flaky salt, 1 tsp vanilla to a ribbon holding 3 sec. Dip warm tops once, twist, set 10 min.
"""


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
