"""Write the vanilla-coffee room scent recipe entry."""

import os

ENTRY = """Velvet Café Simmer Pot
Ingredients: 750ml water; 35g whole coffee beans, lightly cracked; 1 vanilla pod (3g), split and scraped; 8g cocoa nibs; 6g fresh orange peel, white pith removed; 3 green cardamom pods (1g), cracked; 12g dark brown sugar; 1g fine sea salt.
Method: Add all to a small saucepan. Bring just to a simmer, then keep at the gentlest simmer, uncovered, 45-90 minutes, topping up with 100ml hot water if it falls below 500ml. Never boil hard or leave unattended.
Scent: warm espresso softened by creamy vanilla, dark cocoa and caramel, lifted by orange and cardamom—like a quiet luxury café, never bitter or sugary.
Reuse: cool, refrigerate up to 2 days, reheat once. Room scent only; do not drink or apply to skin."""


OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
