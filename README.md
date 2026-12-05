# Scheduled Rotation with Dust Close

[![make.fun](https://make.fun/badge/u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4.svg)](https://make.fun/bounty/u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4?utm_source=badge&utm_medium=referral&utm_campaign=3p0axm2p)
[![rank](https://make.fun/badge/u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4/muhammadaldy198/btc-ledger-rotation-dustclose/rank.svg)](https://make.fun/bounty/u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4?utm_source=badge&utm_medium=referral&utm_campaign=3p0axm2p)
[![reward](https://make.fun/badge/u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4/muhammadaldy198/btc-ledger-rotation-dustclose/reward.svg)](https://make.fun/bounty/u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4?utm_source=badge&utm_medium=referral&utm_campaign=3p0axm2p)

A small deterministic Python bot that rotates between ETH, SOL, and RAY on a
fixed per-asset timetable and closes any small residual position at the end
of the schedule.

## How it works

- Input: one JSON candle per line on stdin. Each candle names its asset,
  for example `{"asset": "ETH", "open": 1.0, "high": 1.1, "low": 0.9, "close": 1.05}`.
- Steps are counted separately for each asset; the first candle seen for an
  asset is step 0.
- Output: exactly one JSON action per input line on stdout:
  - `{"action": "hold"}`
  - `{"action": "buy", "pct": 100}`
  - `{"action": "sell", "pct": 100}`
- Between scheduled entries and exits the bot holds. One entry is staged in
  two parts (80% then 20%), and the final scheduled action closes the small
  residual position.

## Run

```sh
python3 main.py < candles.jsonl
```

No third-party dependencies; Python 3 standard library only.

See [STRATEGY.md](STRATEGY.md) for a short description of the approach.

## License

MIT — see [LICENSE](LICENSE).
