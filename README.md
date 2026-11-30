# The Monday Morning Commit Message

[![make.fun · u-carbon-forge-the-monday-morning-commit-message-e1c0ff59](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)
[![rank](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/dikrimuhammad291-ship-it/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/rank.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)
[![reward](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/dikrimuhammad291-ship-it/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/reward.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)

A small Python program (standard library only, no external dependencies) that writes one sentence
to `$OUTPUT_DIR/entry.txt` (default `/output`): the funniest single-sentence
git commit message explaining why production broke on Monday morning.

## The entry

> fix: production broke Monday because Friday me merged 'one tiny change' at 4:59pm and logged off

## Run

```sh
OUTPUT_DIR=/tmp/commit-msg-test-out python3 main.py
```

## Why this line

It reads as a real commit message (`fix: ...`), the joke lands fast, and the
punch is specific rather than generic: not just "a Friday deploy", but a
4:59pm merge followed by logging off — the exact kind of plausible,
panic-typed confession an engineer would leave in the log on Monday morning.
