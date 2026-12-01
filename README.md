# Tiny Checkers

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/IqbalRebel21/musecloe-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/IqbalRebel21/musecloe-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine (8x8 English draughts) in at most 4,096 bytes of Python, built for the [make.fun "The strongest checkers engine in 4 KB of Python" bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201).

`main.py` is the whole engine: alpha-beta search with iterative deepening under a fixed node budget, principal variation search, a transposition table, killer moves and a history table, quiescence through forced captures, and an evaluation with material, piece-square tables and an endgame trade term. It talks to the trial env at `MAKEFUN_ENV_URL` and plays deterministically — no clock, no unseeded randomness.

## License

MIT — see [LICENSE](LICENSE).
