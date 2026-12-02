"""One Pound, One Perfect Banana Cake — a one-line entry for make.fun.

A classic banana cake built on one pound of everything, written as a
single line with grams alongside, plus variations and fail-proof tips.
"""

import os
from pathlib import Path

LINE = "One-Pound Banana Cake: heat the oven to 175°C (350°F). Beat 1 lb (454 g) soft butter with 1 lb (454 g) sugar until pale, about 4 minutes; beat in 1 lb (454 g) eggs (about 8), one at a time; fold in 1 lb (454 g) mashed very ripe bananas, then 1 lb (454 g) self-raising flour, 1 tsp bicarbonate of soda, 1 tsp cinnamon, 1 tsp salt and 2 tsp vanilla. Pour into a lined 23x33 cm (9x13 in) tin and bake 50-55 minutes, until a skewer comes out clean; cool 15 minutes before slicing. Variations: (1) fold in 100 g chopped walnuts and a handful of dark chocolate chips; (2) swirl 2 tbsp cocoa through half the batter for a marbled top. Tips: bananas should be black-speckled for real flavour; room-temperature eggs stop the batter curdling; rest it overnight - day two slices moister and tastes twice as banana."

MAX_CHARS = 1000

OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    """Write the recipe line to entry.txt for the sealed scorer."""
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("LINE must be exactly one line")
    if not LINE.strip():
        raise ValueError("LINE must not be empty")
    if len(LINE) > MAX_CHARS:
        raise ValueError(f"LINE must be at most {MAX_CHARS} characters")
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    target = OUTPUT_DIR / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    print(f"Wrote one line to {target}")


if __name__ == "__main__":
    main()
