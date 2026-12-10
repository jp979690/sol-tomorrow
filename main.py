#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call — entry program.

Writes one sentence to /output/entry.txt: an exact SOL/USD price call
for tomorrow plus the single catalyst behind it.

The call: SOL closes tomorrow at $148, up about 3%, driven by the
Jupiter airdrop snapshot pulling fresh inflows into Solana. One level,
one day, one catalyst — concrete, clear, and stated with conviction.

Deterministic: no input, no network, same bytes on every run.
"""

import os

SENTENCE = (
    "SOL closes tomorrow at $148, up 3%, as the Jupiter airdrop "
    "snapshot pulls fresh inflows into Solana."
)


# The sealed scorer accepts 1 to 160 characters; guard the sentence at runtime.
assert 1 <= len(SENTENCE) <= 160, "entry sentence must be 1-160 characters"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
