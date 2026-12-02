# Tiny checkers v2

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Mardanyxyz/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Mardanyxyz/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)


A 4 KB checkers engine (English draughts, OpenSpiel rules) for the
make.fun tiny-checkers bounty. Bitboard alpha-beta with PVS, a
transposition table, killer-move ordering, quiescence through forced
captures, and a tapered material + piece-square evaluation with
endgame mop-up. The search uses a fixed 13,000-node budget per move:
no clock, no randomness, so every trial replays move for move.

Local practice trials (kit `program/env` + scorer, 1 CPU):

- trial-0: Elo 1122 (5W 15D 4L), 282 s thinking
- trial-1: Elo 1195 (6W 13D 5L), 254 s thinking
- trial-2: Elo 1217 (2W 18D 4L), 280 s thinking
- trial-3: Elo 1138 (5W 13D 6L), 225 s thinking
- trial-4: Elo 1151 (2W 15D 7L), 248 s thinking

Mean Elo 1165 over the five instances, vs v1's 1030. Max single
move 1.34 s; whole trials well inside the 360 s clock.

## Files

- `main.py` — the whole engine, 4,095 bytes, Python 3.13 stdlib only
- `LICENSE` — MIT
