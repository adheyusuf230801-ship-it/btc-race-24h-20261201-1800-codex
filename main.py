"""Deterministic CBBTC dip/rebound trader for bars-replay/v1.

The bot keeps one long position at a time. It buys after a 30-basis-point
five-bar dip when the close is below the ten-bar local mean, then exits at an
80-basis-point marked gain or a 120-basis-point marked loss. Full available
cash is used on entry; the bounded stop and one-position cap keep exposure
finite while allowing winners to compound. All decisions use delivered bar
values and integer arithmetic for repeatable replay logs.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "vendor"))
import makefun_bars

LOOKBACK = 5
ENTRY_BPS = 30
TAKE_BPS = 80
STOP_BPS = 120
TREND_BARS = 10
MAX_SLIPPAGE_BPS = 10_000

closes = []


def on_batch(state, batch):
    """Return at most one order after incorporating the current CBBTC close."""
    bar = next((item for item in batch["bars"] if item["symbol"] == "CBBTC"), None)
    if bar is None:
        return []
    close = int(bar["c"])
    closes.append(close)
    if state.warming_up:
        return []

    held = state.positions.get("CBBTC")
    if held is not None:
        marked = state.value("CBBTC", held.qty)
        if marked * 10_000 >= held.cost * (10_000 + TAKE_BPS):
            return [{"side": "sell", "symbol": "CBBTC", "qty": held.qty,
                     "max_slippage_bps": MAX_SLIPPAGE_BPS}]
        if marked * 10_000 <= held.cost * (10_000 - STOP_BPS):
            return [{"side": "sell", "symbol": "CBBTC", "qty": held.qty,
                     "max_slippage_bps": MAX_SLIPPAGE_BPS}]
        return []

    if len(closes) <= max(LOOKBACK, TREND_BARS):
        return []
    previous = closes[-1 - LOOKBACK]
    trend_mean = sum(closes[-TREND_BARS:]) // TREND_BARS
    dipped = close * 10_000 <= previous * (10_000 - ENTRY_BPS)
    if dipped and close < trend_mean:
        amount = int(state.cash)
        minimum = int(state.hello["fees"]["min_notional_quote_units"])
        if amount >= minimum:
            return [{"side": "buy", "symbol": "CBBTC",
                     "notional_quote_units": amount,
                     "max_slippage_bps": MAX_SLIPPAGE_BPS}]
    return []


makefun_bars.run(on_batch)
