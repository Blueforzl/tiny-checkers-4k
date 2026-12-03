# tiny-checkers-4k

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Blueforzl/tiny-checkers-4k/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Blueforzl/tiny-checkers-4k/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A strong checkers engine in 4,096 bytes of Python. `main.py` is the whole
engine: full English-draughts rules (forced captures, multi-jumps, crowning
ends the move), negamax alpha-beta with a transposition table, capture
quiescence, iterative deepening to a fixed 12,000-node budget per move
(never a clock, so replays match), and a material + advancement + king
centralisation evaluation. It talks to the game env over HTTP.

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py
```

## Files

- `main.py` — the engine (<= 4,096 bytes, Python 3.13 stdlib only)
- `LICENSE` — MIT
- `BUILD_REPORT.md` — how it was built and graded (not part of the entry)

---

<sub>Entered on [make.fun](https://make.fun/?ref=y-hanshan&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
