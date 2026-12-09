"""ETH Tomorrow: Sharpest Price Call Wins -- Akun 1 (@walta-exchange).

Reviser rewrite (9 Dec 2026 ~06:55 WITA). Writes the single sharpest
one-to-two sentence ETH call for the next trading day (10 Dec 2026)
to /output/entry.txt.

Live data checked at revision time (CoinGecko, 9 Dec 2026 ~06:55 WITA):
- ETH $1,433.98, -1.66% in 24h; 30-day range $1,328.51-$2,132.14,
  down ~32.5% from ~$2,124 a month ago; weekend flush low ~$1,247,
  bounce already stalled near $1,500.
- US spot ETH ETFs: 15 straight sessions of net outflows (~$365M
  last week) -- institutional flow still leaving.
- Catalyst: the Fed's Dec 8-9 FOMC decision, due Wed 9 Dec 2:00 PM ET
  (10 Dec 03:00 WITA), widely expected to be a 25bp hike to
  4.00-4.25% -- a hawkish hike into a broken tape.
- Direction: short -- the oversold bounce runs out of fuel.
  Invalidation: a daily close above $1,512, the resistance that
  capped the bounce.

Entry rules (kit): 1-2 sentences, 1-240 UTF-8 chars, one direction,
one specific checkable catalyst, one exact invalidation price.
Stdlib only. No network, no secrets, no files outside this repo.
"""

import os

ENTRY = (
    "Short ETH tomorrow: the Fed's expected 25bp hike on Dec 9 lands on "
    "a market down 32% in a month with 15 straight days of ETF outflows, "
    "so the oversold bounce runs out of fuel. "
    "Wrong if ETH closes above $1,512."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
