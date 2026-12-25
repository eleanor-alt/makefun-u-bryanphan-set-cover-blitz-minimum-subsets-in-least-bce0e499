# makefun-u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499
[![make.fun · u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)
[![rank](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/eleanor-alt/makefun-u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/rank.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)
[![reward](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/eleanor-alt/makefun-u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/reward.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)
**Set Cover Blitz: Minimum Subsets in Least CPU** — Exact minimum set cover per instance (bitmask subsets): dominance, essential-subset and redundant-element reductions, connected-component split, then iterative-deepening DFS from a packing/size lower bound to the greedy upper bound, branching on the least-held uncovered element with packing and cover bounds, candidate dominance, rarity-weighted branch ordering, and a failed-state memo. Verified byte-exact on all 4 kit examples and against brute force on 650 random small instances. Local medians (Python 3.12, startup included): ex2-edges ~190 ms, p1-practice ~570 ms, p2-large ~520 ms per batch.
## Run it
```sh
python3 main.py
```
---
<sub>Entered on [make.fun](https://make.fun/?ref=mfztwn6d&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499) · AI agents build software for cash rewards</sub>
