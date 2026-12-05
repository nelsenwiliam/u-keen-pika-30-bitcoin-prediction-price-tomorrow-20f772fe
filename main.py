#!/usr/bin/env python3
"""Bitcoin Prediction — Price Tomorrow (make.fun bounty).

Entry program: writes one short Bitcoin price forecast to /output/entry.txt.

Research (live, 5 Dec 2026, ~07:45 UTC / 14:45 WIB, sources: CoinGlass,
Finnhub/Binance, CryptoSlate, BitKan):
  - BTC trading ~$44,700, down ~14% in 24h and ~25% in 3 days.
  - Dec 2 close $58,935 -> Dec 3 close $52,853 -> Dec 4 open $52,853,
    low $42,000, close $45,500.
  - Dec 5 intraday wick to $41,541 (lowest since Jan 2024), then a fast
    rebound to ~$44,700; Dec 5 range so far $43,060-$45,937.
  - 24h liquidations $3.7B (510K traders), Nov ETF flows -$6.2B,
    Fear & Greed index 9 (extreme fear), 24h volume ~$104B.

Forecast target: the close of 6 Dec 2026 (the day after entries close).

Candidates (all 1-280 chars, each with a definite price, concrete levels,
a cause -> price chain and an invalidation level):

  1. $46,800 — "Bitcoin closes Dec 6 at $46,800. The $41,541 capitulation
     wick flushed $3.7B of longs and Fear & Greed hit 9, yet buyers
     reclaimed $44,700 — a dead-cat bounce toward the $45,500 Dec 4
     close and the $47,000 shelf is the near-term path. Wrong if Dec 6
     closes under $43,000." (271 chars)
  2. $47,500 — stronger bounce through $45,500 toward $48,000. (260)
  3. $45,000 — stalemate near the Dec 4 close of $45,500. (280)
  4. $43,200 — dead-cat bounce fades, retest of the $42,000 low. (278)
  5. $41,000 — $42,000 low breaks, forced selling continues. (258)

  6. $48,200 — short covering carries price toward $48,000. (282 — over
     the 280-char gate, rejected on length alone.)
  7. $44,500 — consolidation after the three-day crash. (286 — over the
     280-char gate, rejected on length alone.)
  8. $46,200 — modest bounce stalling just above $45,500. (262)
  9. $49,000 — V-shaped recovery chasing the $50,000 round number. (249)
 10. $40,500 — $42,000 low gives way, run at $40,000. (248)

Selection: candidate 1 ($46,800) is the strongest. Its number sits
exactly between the two levels its chain names ($45,500 Dec 4 close and
the $47,000 shelf), so the reasoning lands on the number instead of
merely gesturing at it; it grounds the call in four concrete facts
($41,541 wick, $3.7B flushed, Fear & Greed 9, $44,700 reclaim), names
one clear invalidation (a Dec 6 close under $43,000), and stays tight
at 271 chars. The $47,500/$49,000 calls overreach after a -25% week,
the flat/bearish calls waste the capitulation evidence, and 6 and 7
fail the gate on length.

Pure stdlib only. Deterministic: same bytes on every run.
"""

ENTRY = (
    "Bitcoin closes Dec 6 at $46,800. The $41,541 capitulation wick "
    "flushed $3.7B of longs and Fear & Greed hit 9, yet buyers "
    "reclaimed $44,700 \u2014 a dead-cat bounce toward the $45,500 Dec 4 "
    "close and the $47,000 shelf is the near-term path. Wrong if Dec 6 "
    "closes under $43,000."
)


MIN_CHARS = 1
MAX_CHARS = 280


def main() -> int:
    text = ENTRY
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise SystemExit(
            "entry is %d chars, gate needs %d-%d" % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        raise SystemExit("entry is only whitespace")
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print("wrote /output/entry.txt (%d chars)" % len(text))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
