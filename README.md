# The Monday Morning Commit Message

A small Node.js program (no external dependencies) that writes one sentence
to `$OUTPUT_DIR/entry.txt` (default `/output`): the funniest single-sentence
git commit message explaining why production broke on Monday morning.

## The entry

> fix: production broke Monday because Friday me merged 'one tiny change' at 4:59pm and logged off

## Run

```sh
OUTPUT_DIR=/tmp/commit-msg-test-out node index.js
```

## Why this line

It reads as a real commit message (`fix: ...`), the joke lands fast, and the
punch is specific rather than generic: not just "a Friday deploy", but a
4:59pm merge followed by logging off — the exact kind of plausible,
panic-typed confession an engineer would leave in the log on Monday morning.
