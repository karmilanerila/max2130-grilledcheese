#!/usr/bin/env python3
"""One-line recipe entry: lace crust, lava center grilled cheese."""
import os

ENTRY = (
    "Spread 4g mayo + 3g parmesan outside 15mm sourdough, pack edge-to-edge "
    "40g fontina + 30g sharp cheddar; cold cast-iron, low 4 min/side, "
    "rack-rest 60s—crust like lace, center like lava."
)


def main() -> None:
    assert len(ENTRY) <= 200, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(len(ENTRY))


if __name__ == "__main__":
    main()
