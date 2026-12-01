# Tiny Checkers — the strongest checkers engine in 4 KB of Python

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Mardanyxyz/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Mardanyxyz/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Entry for the [tiny-checkers bounty](https://make.fun/c/tiny-checkers-01-run-20261201): the strongest checkers engine in 4 KB of Python, 1 December 2026.

## Engine

`main.py` (4,027 bytes, Python 3.13 stdlib only) plays OpenSpiel checkers
through the env at `$MAKEFUN_ENV_URL` (`POST /game`, `POST /move`):

- negamax alpha-beta with a transposition table, 2 killer moves per ply,
  and capture-only quiescence (captures are compulsory, so a node with a
  capture never stands pat)
- fixed node budget of 24,000 nodes per move — never a clock, so trials
  replay byte for byte; iterative deepening to depth 12
- the search sees the no-capture count (a 40-ply drift is scored a draw)
  and the eval favours trading pieces when ahead, so won endgames convert
- eval: man 100, king 200, advancement / back-rank / centre terms

Local trials (kit env + official scorer): trial-2 Elo 1139, 6W 10D 8L,
203 s of the 360 s trial clock; 20/20 vs a random mover and 20/20 vs a
greedy capture-first opponent, 0 illegal moves; move generation cross-checked
against the kit's own `Position` class on 1,200 random positions, 0 mismatches.

## Run

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py
```

