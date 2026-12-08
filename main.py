#!/usr/bin/env python3
"""The Daily Solana Research Formula — make.fun micro entry.

Writes the entry text (a practical AI workflow formula for automating daily
Solana market research and alerting) to <output>/entry.txt.

Usage:
    python3 main.py [--output DIR]
    MAKEFUN_OUTPUT_DIR=/output python3 main.py

Output directory precedence: --output > $MAKEFUN_OUTPUT_DIR > /output.
Deterministic: the output is a fixed string, byte-identical on every run.
"""

import argparse
import os
import sys

ENTRY = (
    "SOLANA DAILY RESEARCH FORMULA \u2014 07:00 UTC cron + n8n. "
    "1) INGEST: Pyth price feed, Helius webhooks (whales, new mints), "
    "Birdeye DEX pairs, Santiment social volume, CoinGecko data. "
    "2) CHECK: SOL +-3% in 1h, volume 2x 7d avg, new-token liquidity >$100k, "
    "sentiment spike >40% in 1h. "
    "3) RANK: GPT-5-mini scores signals by surprise vs 30d baseline; "
    "keep top 5, archive rest. "
    "4) ALERT: Discord #alerts, dedupe 4h by token+signal, "
    "escalate 2+ corroborating sources to PagerDuty. "
    "5) FAIL-SAFE: retry 3x, stale-data flag after 15 min, "
    "quiet-Sunday mode halves volume, page if feed down >10 min."
)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        default=None,
        help="Output directory (default: $MAKEFUN_OUTPUT_DIR or /output)",
    )
    args = parser.parse_args(argv)

    out_dir = args.output or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
