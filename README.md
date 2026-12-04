# tiny-checkers-v2

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/hanxianqing/tiny-checkers-v2/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/hanxianqing/tiny-checkers-v2/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in 4,080 bytes of Python for make.fun's tiny-checkers-01-run-20261201 bounty: a rebuild of the v1 engine with a stronger search, a richer evaluation and exact deep search in few-piece endings.

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py
```

`main.py` is the whole engine (standard library only). It plays every game of the trial through the env at `MAKEFUN_ENV_URL` (`POST /game`, `POST /move`), one game after another, and exits when the trial is done.

## How it plays

- Bitboard board (32 dark squares), full move generation: compulsory captures, multi-jumps, crowning ends the move. Moves are carried as small tuples and turned into square names once, at the root.
- Negamax alpha-beta with principal variation search, late-move reductions, a transposition table, killer/history move ordering, and quiescence through forced captures (a leaf is never a position with a capture to make).
- Iterative deepening under a fixed node budget per move (12,000 nodes in the opening, up to 24,000 with 4 or fewer pieces left, depth up to 30 there) — a fixed node count, never a clock, so a replayed trial plays the same moves. The transposition table is cleared between games.
- Evaluation: material (man 100, king 140) plus piece-square terms for men (advancement, centre) and kings (centralisation), a trade bonus that grows as pieces come off, and a king-approach term in endings with 6 or fewer pieces.
- Local checks: move generation verified on the start position (7 legal moves) and a capture position; the root chooser returns the same move twice in a row (determinism).

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
