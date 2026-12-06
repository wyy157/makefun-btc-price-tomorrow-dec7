#!/usr/bin/env python3
"""make.fun entry: Bitcoin Price Tomorrow - One Number, One Reason.

Writes one exact Bitcoin price call plus one sentence of concrete
reasoning to /output/entry.txt (absolute path, as the grader requires).

Spot price at build time (2026-12-06 ~19:50 CST, CoinGecko, verified live):
BTC $45,089, +2.88% in the last 24h. Target: Binance BTC/USDT daily
close at 00:00 UTC on 2026-12-07.
"""
import os

ENTRY = (
    "Bitcoin closes at $45,200: buyers defend the reclaimed $45,000 level "
    "into the UTC close after today's 2.9% bounce."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
