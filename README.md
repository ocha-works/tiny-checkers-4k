# Tiny checkers engine

A checkers engine in 4,096 bytes of Python for the
tiny-checkers-01-run-20261201 competition: bitboard move generation,
alpha-beta search with a transposition table, killer moves and history
ordering, quiescence through forced captures, and a material +
piece-square evaluation. It plays through the env at
`MAKEFUN_ENV_URL` and searches to a fixed node budget, never a clock,
so a trial replays the same moves.

## Files

- `main.py` — the whole engine (4,096 bytes)
- `LICENSE` — MIT
