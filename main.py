"""One-line recipe for the perfect grilled cheese.

Mayo-parmesan crust for lace-like crispness, fontina plus sharp
cheddar packed edge-to-edge for a molten center.
"""

import os

CRUST = "Spread 4g mayo + 3g parmesan outside 15mm sourdough, "
FILLING = "pack edge-to-edge 40g fontina + 30g sharp cheddar; "
METHOD = "cold cast-iron, low 4 min/side, rack-rest 60s—"
PAYOFF = "crust like lace, center like lava."

ENTRY = CRUST + FILLING + METHOD + PAYOFF


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
