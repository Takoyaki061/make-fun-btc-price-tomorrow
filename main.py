#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason.

Entry for make.fun bounty u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f.

The program writes one short text to /output/entry.txt: one exact Bitcoin
price in USD for the Binance BTC/USDT daily close at 00:00 UTC on 7 Dec 2026
(the day after the entry deadline), plus one sentence of reasoning.

Market snapshot baked in at build time (5 Dec 2026, ~19:00 UTC; the grading
sandbox has no network, so the call is fixed here, not fetched):
  - Dec 2 close $58,935, Dec 3 close $52,853, Dec 4 close $45,500.
  - Dec 5: opened ~$49,105, flash-crashed to a low of $40,811, bounced to
    ~$43,600. $3.8B of futures liquidations, 510k traders liquidated,
    November ETF outflows -$6.2B, Fear & Greed 9 (extreme fear).

Call logic: after a liquidation flush that wicks to $40,811 and bounces, the
dead-cat bounce retests the nearest overhead shelf -- the Dec 4 close, which
is also the breakdown level of the three-day slide. The call is that shelf.
"""

import os

# Market levels as of the build (Binance BTC/USDT, USD).
DEC_4_CLOSE = 45500      # Dec 4 daily close; breakdown shelf of the slide.
FLASH_CRASH_LOW = 40811  # Dec 5 intraday low.
REBOUND = 43600          # Price at build time, ~19:00 UTC Dec 5.

# The call: the bounce retests the Dec 4 close / breakdown shelf, but only
# because the bounce is holding -- the rebound sits above the midpoint of
# the flush low and the shelf, so trapped longs still have a reason to exit
# at the retest instead of the slide resuming. If the bounce had failed
# that midpoint, the call would be the round-number magnet below the low.
MIDPOINT_LOW_TO_SHELF = (FLASH_CRASH_LOW + DEC_4_CLOSE) // 2
BOUNCE_HOLDING = REBOUND > MIDPOINT_LOW_TO_SHELF

if BOUNCE_HOLDING:
    PRICE_USD = DEC_4_CLOSE
else:  # pragma: no cover - not the case at build time
    PRICE_USD = 40000

REASON = (
    "Dead-cat bounce retests the Dec 4 close and breakdown shelf, "
    "where longs trapped in the three-day slide look to exit."
)

ENTRY_TEXT = f"${PRICE_USD:,} \u2014 {REASON}"


def main() -> None:
    text = ENTRY_TEXT
    # Gate mirror: the sealed scorer needs UTF-8 text of 1 to 280 chars,
    # not only white space.
    encoded = text.encode("utf-8")
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, gate needs 1-280"
    assert text.strip(), "entry must not be only white space"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
