#!/usr/bin/env python3
"""Prediction: Solana's Lowest Price in the Next 24 Hours.

Writes one line to /output/entry.txt: a single predicted lowest SOL price
in USD for the next 24 hours, followed by a few words on why.

The call is fixed at build time from verified CoinGecko data (Dec 8 2026,
~20:42 Dhaka): SOL $59.58, 24h low $58.72, 24h high $62.13, 24h -2.08%,
7d -18.58%. SOL is in a sharp downtrend, rejected at $62.13, so the call
is that the $58.72 support gives way and the low prints at $56.50.

Stdlib only, no network, fully deterministic: the same line is written on
every run, so a fresh output directory and a populated one produce
byte-identical files.
"""

import os

LINE = "$56.50 \u2014 the $62.13 rejection caps every bounce; $58.72 gives way next."


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except PermissionError:
        # The directory already exists but is not writable by this uid's
        # parent check; only proceed if the directory itself is usable.
        if not os.path.isdir(out_dir):
            raise
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
