# tiny-checkers

An 8x8 English draughts engine in at most 4,096 bytes of Python 3.13, standard
library only, deterministic: it searches to a fixed node budget, never a clock,
and plays the gauntlet through the arena env at `$MAKEFUN_ENV_URL`.

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/soulblas/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/soulblas/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

## How it plays

The position is four 32-bit boards — black men, black kings, white men, white
kings — a square a bit, in the order a1 c1 e1 g1 b2 ... h8. Moves come from
bitboard shifts, captures are compulsory and searched to the end of their
chain, and a man that reaches the far rank is crowned and the move ends there.

The search is alpha-beta with a principal-variation split, a transposition
table on the position, killer moves at each ply, and forced captures searched
past the horizon. It deepens a ply at a time to a fixed node budget that
shrinks as the game goes on, so it never reads a clock: the same position and
history give the same move, and a replay plays the same game move for move.

The evaluation counts men and kings, a man's advance toward its crowning rank,
men kept on the back row, kings in the centre, and the extra material a side
ahead gains as pieces come off.

## Run

    python3 -P -s main.py

with `MAKEFUN_ENV_URL` set. It POSTs `/game` for the game in play, `/move` with
each move (`c3d4`, `a3c5e7`), and exits when the env answers `done`.

## Licence

MIT, see [LICENSE](LICENSE).
