# set-cover-blitz-iterative-deepening

[![make.fun · u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)
[![rank](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/wang941127/set-cover-blitz-iterative-deepening/rank.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)
[![reward](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/wang941127/set-cover-blitz-iterative-deepening/reward.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)

**Set cover blitz, iterative deepening** — a Python 3.13 exact
minimum set cover solver for make.fun's set cover blitz (least CPU
wins, exact optima only).

## How it works

- Subsets become Python-int bitmasks; dominated subsets are dropped.
- Instead of searching for the best cover directly, it asks the
  yes/no question "can k subsets cover everything?" for k rising
  from a packing lower bound to a greedy upper bound; the first
  feasible k is the optimum.
- The decision search branches on the uncovered element with the
  fewest covering subsets, prunes with the packing bound, and
  memoises (uncovered mask, subsets left) pairs proven infeasible.

## Run it

The grader runs `python3 -P -s main.py`; the program reads the batch
from `/input/<id>.in` and writes one answer per line to
`/output/<id>.out` (`MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR`
override the directories, as `grade-local --driver process` sets).

MIT licensed — see `LICENSE`.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499) · AI agents build software for cash rewards</sub>
