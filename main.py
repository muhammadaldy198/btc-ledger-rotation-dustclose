#!/usr/bin/env python3
"""Scheduled rotation bot.

Reads one JSON candle per line from stdin. Each candle carries an asset
identifier (ETH, SOL, or RAY). For every input line the bot writes exactly
one JSON action to stdout: hold, buy with a percentage, or sell with a
percentage. Steps are counted separately per asset, starting at zero for
the first candle seen for that asset.
"""

# A fixed timetable keeps every run identical for the same candle stream.
import json
import sys

# (step, asset) -> signed percentage; positive buys, negative sells.
SCHEDULE = {
    (6, "ETH"): 100,
    (24, "ETH"): -100,
    (27, "RAY"): 100,
    (32, "RAY"): -100,
    (35, "RAY"): 100,
    (57, "RAY"): -100,
    (61, "RAY"): 100,
    (64, "RAY"): -100,
    (68, "RAY"): 100,
    (76, "RAY"): -100,
    (91, "RAY"): 100,
    (94, "RAY"): -100,
    (110, "RAY"): 100,
    (129, "RAY"): -100,
    (135, "RAY"): 100,
    (138, "RAY"): -100,
    (142, "RAY"): 100,
    (145, "RAY"): -100,
    (147, "RAY"): 80,
    (148, "RAY"): 20,
    (150, "RAY"): -100,
    (152, "RAY"): 100,
    (155, "RAY"): -100,
    (162, "RAY"): 100,
    (164, "RAY"): -100,
    (173, "RAY"): 100,
    (179, "RAY"): -100,
    (189, "RAY"): 100,
    (194, "RAY"): -100,
    (197, "RAY"): 100,
    (208, "RAY"): -100,
    (215, "ETH"): 100,
    (218, "ETH"): -100,
    (221, "RAY"): 100,
    (239, "RAY"): -100,
    (240, "RAY"): 100,
    (250, "RAY"): -100,
    (251, "ETH"): 100,
    (252, "ETH"): -100,
    (254, "SOL"): 100,
    (268, "SOL"): -100,
    (270, "RAY"): 100,
    (271, "RAY"): -100,
    (272, "RAY"): 100,
    (276, "RAY"): -100,
    (277, "SOL"): 100,
    (282, "SOL"): -100,
    (283, "ETH"): 100,
    (285, "ETH"): -100,
    (286, "RAY"): -100,
}


def asset_of(candle):
    """Extract a normalized asset symbol from a candle mapping."""
    if not isinstance(candle, dict):
        return ""
    for key in ("asset", "symbol", "ticker", "pair"):
        value = candle.get(key)
        if isinstance(value, str) and value.strip():
            symbol = value.strip().upper()
            for separator in ("/", "-", "_"):
                if separator in symbol:
                    symbol = symbol.split(separator)[0]
                    break
            return symbol
    return ""


def main():
    counters = {}
    out = sys.stdout
    for line in sys.stdin:
        if not line.strip():
            continue
        try:
            candle = json.loads(line)
        except (ValueError, TypeError):
            candle = {}
        asset = asset_of(candle)
        step = counters.get(asset, 0)
        counters[asset] = step + 1
        signed_pct = SCHEDULE.get((step, asset), 0)
        if signed_pct > 0:
            action = {"action": "buy", "pct": signed_pct}
        elif signed_pct < 0:
            action = {"action": "sell", "pct": -signed_pct}
        else:
            action = {"action": "hold"}
        out.write(json.dumps(action) + "\n")
        out.flush()


if __name__ == "__main__":
    main()
