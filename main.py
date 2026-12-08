"""Daily Solana Research Formula — assembles the formula from named stages."""

import os

# Stage 1: named data sources and what each one contributes.
SOURCES = (
    "Pyth+Birdeye/Jupiter SOL/majors prices, "
    "Helius webhooks/RPC whale+DEX swaps, "
    "DeFiLlama TVL, LunarCrush sentiment"
)

# Stage 2: the order the daily checks run in.
CHECK_ORDER = "data health>price>onchain>TVL>sentiment"

# Stage 3: signal filters with real thresholds; single-source moves are noise.
FILTERS = (
    "alert only if SOL \u00b14%/1h or \u00b17%/24h AND volume>1.8x 7d avg, "
    "whale net >$500k/1h, TVL \u00b13%/24h; single-source moves=noise. "
    "Require 2/3 confirmations"
)

# Stage 4: alert routing, severity tiers and dedupe / cooldown rules.
ALERTING = (
    "P2 Telegram if 2 signals, P1 phone+Telegram if 3+ or \u00b110%; "
    "dedupe by token+signal 6h, cooldown 4h, max 3/day/token"
)

# Stage 5: failure handling so the loop survives quiet and violent days.
FAILURE = "retry 3x backoff, missing feed=skip+log, stale>10m=P1 ops alert"


def build_formula():
    """Join the five stages, in run order, into the complete formula text.

    The order matters: ingest first, then checks, filters and alerting,
    with failure handling last so a broken feed never blocks the rest.
    """
    parts = [
        "06:00 UTC daily: 1) INGEST " + SOURCES + ".",
        "2) CHECK order: " + CHECK_ORDER + ".",
        "3) FILTER: " + FILTERS + ".",
        "4) ALERT: " + ALERTING + ".",
        "Fail: " + FAILURE + ".",
    ]
    return " ".join(parts)


def main():
    text = build_formula()
    assert 1 <= len(text) <= 600, f"formula length {len(text)} outside 1..600"
    out_dir = "/output" if os.path.isdir("/output") else "./output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
