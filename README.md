[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/jefriidan15/tiny-checkers-01-run-20261201-gc22/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/jefriidan15/tiny-checkers-01-run-20261201-gc22/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# tiny-checkers-01 — gc22

The strongest checkers engine in 4 KB of Python — a bitboard engine in a single 4,047-byte file (`main.py`), stdlib only.

## How it plays

- Bitboard board representation (12 pieces per side on 32 dark squares)
- Negamax search with alpha-beta pruning, principal-variation search (PVS), and quiescence search on captures
- Transposition table for position caching
- Fixed 18,000-node search budget per move, so it plays in reasonable time on any machine

## Run it

```
python3 main.py
```

It speaks JSON over HTTP to the environment URL in `MAKEFUN_ENV_URL` (see `main.py`).

## Local strength

Grade-local Elo ~951 vs the baseline's ~950–955 — honestly tied with the baseline locally. The engine is a different implementation from the other entry in this race (bitboard-based, built from scratch).
