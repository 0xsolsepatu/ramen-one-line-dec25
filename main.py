#!/usr/bin/env python3
"""Write one cookable ramen recipe line (200 characters or fewer)."""

import os

LINE = (
    "Simmer 1L water, 2 tbsp miso, 1 tbsp soy, 1 tsp sesame oil, garlic "
    "and ginger 5 min; cook 90g fresh noodles in it 2 min, top with a "
    "6.5-min egg, spring onion, nori, and chili oil bloomed last."
)


def main() -> None:
    assert len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    for target in ("/output/entry.txt", "output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with open(target, "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
            print(LINE)
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt")


if __name__ == "__main__":
    main()
