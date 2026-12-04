# Kopler BTC Price Call

A single-number BTC/USD forecast for **21:00 WIB (14:00 UTC), 5 December 2026**, written by `main.py` to `/output/entry.txt` (program/v1, 1–280 characters).

[![make.fun bounty](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
[![rank](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/Kopler12/kopler-btc-price-call/rank.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
[![reward](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/Kopler12/kopler-btc-price-call/reward.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)

## The call

**$49,600.** After an 11% capitulation flush to a $47,500 intraday low — the first sub-$50k print since August 2024, with roughly $1B of liquidations clearing leveraged longs — BTC traded at $48,074 at build time. With leverage flushed and shorts crowded, the path into the target hour is a short-covering rally toward the $50,000 psychological magnet that stalls just beneath it, while the ~$52,900 realized price caps any overshoot. A close below $47,500 (the flush low) voids the call.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

## License

MIT — see `LICENSE`.
