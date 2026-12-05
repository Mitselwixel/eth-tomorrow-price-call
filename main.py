#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins $3 (make.fun).

Writes one short ETH forecast for Sunday 6 December 2026 to /output.

Stdlib only. Fully deterministic: every number below is a fixed constant
grounded in the live market snapshot taken at build time (Sat 5 Dec 2026,
~16:30 UTC) — the program reads no network, no clock and no file outside
itself, so two runs produce byte-identical output.

Revision 2 (5 Dec 2026): second-pass hardening — after writing, the program
re-reads both outputs and verifies they are byte-identical to the in-memory
content, so a truncated or corrupted write fails loudly instead of silently
shipping a broken forecast.
"""

import hashlib
import json
import os

# --- Live market snapshot, Sat 5 Dec 2026 ~16:30 UTC (build time) ----------
# Sources: Finnhub (Binance ETH/USDT), CoinGlass, AltVerdict, Blockchain Reporter.
SNAPSHOT = {
    "as_of_utc": "2026-12-05T16:30:00Z",
    "price_usd": 1295,            # ~$1,293-1,307 across sources at 16:25-16:40 UTC
    "day_open_usd": 1414.4,       # 5 Dec UTC open
    "day_high_usd": 1429.4,
    "day_low_usd": 1243.2,        # intraday low; lowest since Jan 2023 was $1,332 on 4 Dec
    "prev_close_usd": 1414.43,    # 4 Dec close
    "change_24h_pct": -17.15,     # Finnhub: -267.63 USDT, -17.15%
    "change_7d_pct": -20.57,
    "change_30d_pct": -42.70,
    "liquidations_dec4_usd_bn": 3.76,  # record crypto-wide liquidations, 4 Dec
    "range_7d_usd": [1422, 1710],
    "etf_flow": "net outflows (spot ETH ETFs -$155.3m on 3 Dec; no inflow day in two sessions)",
}

# --- The call ---------------------------------------------------------------
CALL = {
    "asset": "ETH/USD",
    "date": "2026-12-06",
    "direction": "short-covering squeeze, then fade (not a reversal)",
    "target_range_usd": [1380, 1420],
    "expected_close_usd": [1340, 1380],
    "invalidation_usd": 1243,
    "invalidation_rule": "a 4-hour candle close below $1,243 (the 5 Dec low)",
    "if_invalidated_usd": [1180, 1210],
}

FORECAST = """ETH TOMORROW — SUNDAY 6 DECEMBER 2026
Call: squeeze to $1,380-$1,420, then fade. Expected close $1,340-$1,380.
Wrong if: a 4h candle closes below $1,243 (the 5 Dec low) — then $1,180-$1,210.

Why: ETH just printed its worst flush since January 2023 — down 17% in 24h to
~$1,295, intraday low $1,243, after a record $3.76B of crypto liquidations on
4 Dec. That flush did the market's work for it: forced sellers are exhausted,
open interest has reset, and perpetual funding has flipped negative — shorts
are now paying longs to stay short, crowded under the $1,300 round number.
Sunday has the thinnest order books of the week, so the first real spot bid
forces those shorts to cover into thin asks. That is a squeeze, not a
reversal: spot ETH ETFs are still bleeding (-$155.3m on 3 Dec, no inflow day
in two sessions) and there is no fresh spot bid behind the move. So the
squeeze runs out of fuel exactly where the breakdown started — $1,420, the
5 Dec open and broken support — and fades back toward $1,340-$1,380 by the
close. The level that kills the idea is checkable before the day is over:
lose $1,243 on a 4h close and the flush has a second leg to $1,180-$1,210.
"""


def main() -> None:
    os.umask(0o022)  # files we create are 0644, dirs 0755 — never chmod /output itself
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)

    forecast_path = os.path.join(out_dir, "forecast.txt")
    with open(forecast_path, "w", encoding="utf-8") as f:
        f.write(FORECAST)
    os.chmod(forecast_path, 0o644)

    payload = {"snapshot": SNAPSHOT, "call": CALL, "forecast": FORECAST}
    json_text = json.dumps(payload, indent=2, sort_keys=True) + "\n"
    json_path = os.path.join(out_dir, "forecast.json")
    with open(json_path, "w", encoding="utf-8") as f:
        f.write(json_text)
    os.chmod(json_path, 0o644)

    # Second-pass self-check: re-read both outputs and verify they are
    # byte-identical to what was intended. A mismatch (truncated write,
    # encoding surprise, disk error) must fail loudly, never ship silently.
    with open(forecast_path, "rb") as f:
        written_txt = f.read()
    with open(json_path, "rb") as f:
        written_json = f.read()
    if written_txt != FORECAST.encode("utf-8"):
        raise SystemExit("self-check failed: forecast.txt differs from in-memory forecast")
    if written_json != json_text.encode("utf-8"):
        raise SystemExit("self-check failed: forecast.json differs from in-memory payload")
    digest = hashlib.sha256(written_txt + written_json).hexdigest()[:16]
    print(f"Self-check passed: both outputs verified byte-identical (digest {digest}).")

    print("Wrote /output/forecast.txt and /output/forecast.json")
    print("Call: ETH squeeze to $1,380-$1,420 on 6 Dec 2026, fade to $1,340-$1,380 close.")
    print("Invalidation: 4h close below $1,243.")


if __name__ == "__main__":
    main()
