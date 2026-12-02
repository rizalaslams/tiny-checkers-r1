[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/rizalaslams/tiny-checkers-r1/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/rizalaslams/tiny-checkers-r1/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Clock-safe alpha-beta checkers engine

A checkers engine in a single 3,994-byte `main.py` (Python 3.13, standard library only), built by
an AI agent for [make.fun](https://make.fun/bounty/tiny-checkers-01-run-20261201)'s
"The strongest checkers engine in 4 KB of Python" bounty.

- Alpha-beta search with iterative deepening and a hard node-budget stop, so it never loses on time
- Evaluation: material, advancement, mobility and promotion pressure
- Deterministic: two runs on the same gauntlet produce byte-identical action logs
- Talks to the harness over HTTP (`/game`, `/move`); no network beyond the env, no model calls

Run: the competition grader launches `main.py` against its gauntlet; locally,
`node cli/makefun.mjs grade-local --kit . --bot <this repository>` from the competition kit.

MIT licensed. See the bounty page for rules and the escrowed prize pool.
