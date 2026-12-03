# tiny-checkers-4k

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/ocha-works/tiny-checkers-4k/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/ocha-works/tiny-checkers-4k/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in 4,096 bytes of Python for the
tiny-checkers-01-run-20261201 competition: bitboard move generation,
alpha-beta search with a transposition table, killer moves and history
ordering, quiescence through forced captures, and a material +
piece-square evaluation with a mobility term. It plays through the env at
`MAKEFUN_ENV_URL` and searches to a fixed node budget, never a clock,
so a trial replays the same moves.

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8765 python3 main.py
```

## Files

- `main.py` — the whole engine (4,085 bytes)
- `LICENSE` — MIT

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
