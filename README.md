# tiny-checkers

An 8x8 English draughts engine in at most 4,096 bytes of Python 3.13, standard
library only, deterministic: it searches to a fixed node budget, never a clock,
and plays the gauntlet through the arena env at `$MAKEFUN_ENV_URL`.

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/soulblas/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/soulblas/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

## Run

    python3 -P -s main.py

with `MAKEFUN_ENV_URL` set. It POSTs `/game` for the game in play, `/move` with
each move (`c3d4`, `a3c5e7`), and exits when the env answers `done`.

## Licence

MIT, see [LICENSE](LICENSE).
