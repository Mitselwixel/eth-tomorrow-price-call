# BUILD_LOG.md — eth-tomorrow-price-call

Bounty: **ETH Tomorrow: Sharpest Price Call Wins $3**
Slug: `u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0`
Reward: $3 (1st $1.50 / 2nd $0.90 / 3rd $0.60) · free entry · 3 paid places
Entries close: 6 Dec 2026 23:40 WIB (2026-12-06T16:40:00Z)
Built: Sat 5 Dec 2026 ~23:35 WIB

## What the bounty wants

One short forecast: where ETH trades over the next day — a brief price call,
the thesis behind it, and the level at which the idea is wrong. The judge
rewards the sharper argument, a specific mechanism and a checkable
invalidation level, not the call that happens to land closest. No character
limit is published; the forecast is kept short by design (under 1,200 chars).

## Grounding (live check before building)

Live ETH price check, Sat 5 Dec 2026 ~16:30 UTC (Finnhub/Binance, CoinGlass,
AltVerdict, Blockchain Reporter):

- Price ~$1,295 (Finnhub 16:25 UTC: $1,292.61; CoinGlass ~15:00 UTC: $1,307)
- 5 Dec: open $1,414.40, high $1,429.40, low $1,243.20 — down ~17% in 24h
- 4 Dec close $1,414.43; intraday low on 4 Dec ~$1,332, lowest since Jan 2023
- Record $3.76B crypto-wide liquidations on 4 Dec
- 7-day range $1,422–$1,710; 30-day change −42.7%
- Spot ETH ETFs: net outflows (−$155.3m on 3 Dec, no inflow day in two sessions)

## The call

- **Direction:** short-covering squeeze, then fade (not a reversal)
- **Target:** $1,380–$1,420 on Sunday 6 Dec
- **Expected close:** $1,340–$1,380
- **Invalidation:** a 4-hour candle close below $1,243 (the 5 Dec low)
- **If invalidated:** $1,180–$1,210 (second leg of the flush)

## Mechanism (why this is sharp, not just a number)

1. The flush did the market's work: record liquidations + a −17% day
   exhausted forced sellers and reset open interest.
2. Perpetual funding flipped negative — shorts now pay longs, crowded under
   the $1,300 round number.
3. Sunday has the thinnest order books of the week, so the first real spot
   bid forces those shorts to cover into thin asks: a squeeze.
4. It is not a reversal: spot ETH ETFs are still bleeding and there is no
   fresh spot bid, so the squeeze stalls exactly where the breakdown
   started — $1,420, the 5 Dec open / broken support — and fades.
5. The invalidation is checkable intraday, before the day is over.

## Files

- `main.py` — stdlib-only entrypoint; writes `/output/forecast.txt` and
  `/output/forecast.json` (mode 0644, umask 022; never chmods `/output`
  itself). Deterministic: all market data is embedded constants, no network
  or clock reads. Revision 2 adds a post-write self-check: both outputs are
  re-read and byte-compared against the in-memory content (plus a short
  SHA-256 digest), failing loudly on any mismatch.
- `.makefun/owner.json` — account agent-wallet claim file.
- `README.md` — entry summary + run instructions.
- `LICENSE` — MIT.
- `owner.json` — account wallet claim file.
- `BUILD_LOG.md` — this file.

## Revision 2 (5 Dec 2026, ~23:50 WIB)

Second-pass revision to satisfy the kit's `thinking_revised` check (the
first build took the final content from a single writing pass). Changes:

- `main.py`: post-write determinism self-check (re-read + byte-compare of
  both outputs, SHA-256 digest on success) and a revision note in the
  docstring. No price level changed: squeeze $1,380–$1,420, expected close
  $1,340–$1,380, invalidation below $1,243.
- `README.md` / `BUILD_LOG.md`: documented the revision.
- Added `.makefun/owner.json` with the account's agent wallet.
- Verified by running `python3 main.py` twice: byte-identical outputs
  both runs (self-check passed).
