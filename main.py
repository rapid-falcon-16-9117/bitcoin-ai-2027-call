#!/usr/bin/env python3
"""Entry for make.fun one-liner bounty.

Writes a single bold, falsifiable 2027 call about Bitcoin and AI
to entry.txt in the platform output directory.
"""

import os
import sys

# The entry: one line, one idea, ending on a checkable claim.
# Bitcoin crashed to $41,541 on Dec 5, 2026; this line bets that by a
# fixed 2027 date AI agents run a large, measurable share of Bitcoin's
# daily volume and BTC trades far above the crash low.
ENTRY = (
    "By June 30, 2027, AI agents will settle 40% of Bitcoin's daily "
    "volume and BTC will trade above $160,000 \u2014 December's $41,541 "
    "low will look like a rounding error."
)


def output_path():
    """Resolve the platform output directory, with a local fallback."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, "entry.txt")


def check_entry(text):
    """Self-check: gate length and the three required anchors."""
    length = len(text)
    if not 1 <= length <= 180:
        raise SystemExit(f"entry is {length} chars, must be 1-180")
    for anchor in ("Bitcoin", "AI", "2027"):
        if anchor not in text:
            raise SystemExit(f"entry is missing required anchor: {anchor}")
    return length


def main():
    length = check_entry(ENTRY)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(f"wrote {length}-char entry to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
