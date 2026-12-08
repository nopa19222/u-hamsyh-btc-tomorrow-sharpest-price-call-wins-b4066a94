#!/usr/bin/env python3
"""BTC call for tomorrow: direction, catalyst, invalidation.

Writes the call to entry.txt inside the output directory given by
OUTPUT_DIR (default /output). Standard library only, no network, no
secrets. The output directory itself is never removed or recreated --
files are only written inside it.
"""

import os

CALL = (
    "BTC pushes to $50,000 tomorrow on the Fed decision: it reclaimed "
    "$47,400 after the $40,800 washout, and BlackRock, Coinbase and "
    "Fidelity backing a quantum-resistant signature plan keeps "
    "dip-buyers aggressive. "
    "Invalid if BTC closes the day below $46,000."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(CALL)


if __name__ == "__main__":
    main()
