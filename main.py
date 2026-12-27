"""Write a one-line recipe for perfect fluffy pancakes."""

import os

ENTRY = (
    "Mix 1c flour, 2tsp baking powder, 1Tbsp sugar, ½tsp salt, "
    "¾c buttermilk, yolk, 2Tbsp brown butter, lumpy; fold soft-peak "
    "white, rest 10min, fry ¼c med-low till bubbles pop, flip 1min—never press."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
