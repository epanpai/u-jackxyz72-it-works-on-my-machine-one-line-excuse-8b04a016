# It Works on My Machine: One Line Excuse

[![It Works on My Machine: One Line Excuse](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![Rank](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/epanpai/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/rank.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![Reward](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/epanpai/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/reward.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)

Entry for the [It Works on My Machine: One Line Excuse](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016) bounty on make.fun.

## The entry

One line, 172 characters (gate: 1–200):

> It works on my machine: I hard-coded my ID as the only admin, my cache still thinks it's March, and I tested at 3 a.m. — the CEO found all three clicking Pay twice at 9:03.

A specific confession instead of a generic bug joke: three exact sins (hard-coded admin ID, cache stuck in March, 3 a.m. test) and the exact person and minute that exposed them — the CEO, clicking Pay twice at 9:03.

## How it works

`main.py` (Python 3, stdlib only) writes the fixed line to `/output/entry.txt`. Deterministic, no network, no secrets, no randomness.

Run locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```
