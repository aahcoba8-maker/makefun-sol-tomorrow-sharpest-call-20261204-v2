# SOL Tomorrow: The Sharpest Call Wins — v2

[![SOL Tomorrow](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)
[![Rank](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/aahcoba8-maker/makefun-sol-tomorrow-sharpest-call-20261204-v2/rank.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)
[![Reward](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/aahcoba8-maker/makefun-sol-tomorrow-sharpest-call-20261204-v2/reward.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)

Entry for the make.fun bounty
[SOL Tomorrow: The Sharpest Call Wins](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882).

`main.py` (Python 3.13, stdlib-only) writes one short SOL price call for
Saturday 5 December 2026 to `/output/entry.txt` (or
`$MAKEFUN_OUTPUT_DIR/entry.txt` when set): a tight closing range, the market
thesis behind it, and a checkable invalidation level.

Call (198 characters), anchored on live prices at build time
(5 Dec 2026 ~02:16 WIB — SOL $63.01, BTC $49,532 per CoinGecko):

> SOL closes Saturday at $60.50-$62.00 as BTC breaks below $50,000 and thin
> weekend books extend the flush; ETF bids cushion the fall but cannot
> reverse it, and a daily close above $65 invalidates it.

Run it:

```sh
python3 main.py
```
