#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins -- entry program (v2).

Writes one short SOL price call for Saturday 5 December 2026 to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

Call anchored on live prices checked at build time (5 Dec 2026 ~02:16 WIB):
SOL $63.01 (-6.3% 24h), BTC $49,532 (-4.1% 24h) per CoinGecko.
BTC has broken below $50,000 and SOL is flushing with it; thin weekend
books extend the slide, ETF bids only cushion it.
"""

import os
import sys

CALL = (
    "SOL closes Saturday at $60.50-$62.00 as BTC breaks below $50,000 "
    "and thin weekend books extend the flush; ETF bids cushion the fall "
    "but cannot reverse it, and a daily close above $65 invalidates it."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(CALL)
    print(f"wrote {path}: {len(CALL)} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
