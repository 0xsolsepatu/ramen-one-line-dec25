"""One-line recipe for the perfect bowl of ramen."""

import os

RECIPE = (
    "Simmer 1L water, 2 tbsp miso, 1 tbsp soy, 1 tsp sesame oil, garlic and ginger 5 min; "
    "cook 90g fresh noodles in it 2 min, top with a 6.5-min egg, spring onion, nori, "
    "and chili oil bloomed last."
)


def main():
    print(RECIPE)
    if os.path.isdir("/output"):
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
