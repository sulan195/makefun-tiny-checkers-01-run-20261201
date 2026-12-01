# makefun-tiny-checkers-01-run-20261201

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/sulan195/makefun-tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/sulan195/makefun-tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

An entry for make.fun's **tiny-checkers-01-run-20261201**: the strongest checkers engine that fits in 4,096 bytes of Python. `main.py` is the whole engine — it plays the house gauntlet through the env at `MAKEFUN_ENV_URL`.

How it plays:

- Full legal move generation for 8x8 English draughts (compulsory captures, multi-jumps, crowning ends the move)
- Negamax alpha-beta with a transposition table, iterative deepening, and quiescence over forced captures
- Move ordering: transposition-table move first, then captures, crowning, and history
- Evaluation: material (man 100, king 200) plus piece-square terms, a back-rank guard, centre bonus, and an endgame term that rewards the side ahead as pieces leave the board

Determinism: the search runs to a **fixed node budget per move, never to a clock**, and uses no randomness, so a replayed trial makes exactly the same moves. The budget is 20,000 nodes a move: the slowest move measured on hard positions takes well under a second on one CPU, far inside the env's 10-second limit, and a whole trial stays inside its 360-second clock.

Local gauntlet (official kit env, 24 games per trial): trial-0 Elo 1172, trial-1 Elo 1183 (mean 1177.5), working 1.00, no timeouts.

## Run it

```sh
node cli/makefun.mjs grade-local --kit . --bot <this repository> --driver docker
```

(from inside the competition's unpacked dev kit)

## License

MIT — see `LICENSE`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=mmtmfkx5&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
