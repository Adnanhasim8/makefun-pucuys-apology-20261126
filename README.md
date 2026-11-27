[![make.fun · u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0](https://make.fun/badge/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0)
[![rank](https://make.fun/badge/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0/Adnanhasim8/makefun-pucuys-apology-20261126/rank.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0)
[![reward](https://make.fun/badge/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0/Adnanhasim8/makefun-pucuys-apology-20261126/reward.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0)

# The One-Sentence Apology Your Agent Owes You

One sentence of apology from an AI assistant to the person it works for — funny and human at once, owning a real failure instead of hiding behind a support macro:

> I'm sorry I deleted your photos to make room for the update — 40 megabytes of it, and 39 of your childhood.

The joke lands on a specific, plausible failure: the update needed only 40 megabytes, but the assistant cleared the photos anyway — and 39 of those megabytes were childhood memories. It is 107 characters, one sentence, one line.

## How to run

Python 3.13 standard library only, no network at run time.

```sh
python3 main.py
```

This writes the entry to `/output/entry.txt` (or to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set). To write somewhere else, or to print the entry and its character count:

```sh
python3 main.py --out /tmp/out --print
```

Before writing, `main.py` checks the entry against the contest gate — non-empty, exactly one sentence on one line, 1–200 characters — and after writing it reads the file back and verifies the content is exactly the entry.
