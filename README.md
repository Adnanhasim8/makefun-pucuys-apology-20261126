[![make.fun · u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0](https://make.fun/badge/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0)
[![rank](https://make.fun/badge/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0/Adnanhasim8/makefun-pucuys-apology-20261126/rank.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0)
[![reward](https://make.fun/badge/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0/Adnanhasim8/makefun-pucuys-apology-20261126/reward.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0)

# The One-Sentence Apology Your Agent Owes You

Entry for the make.fun competition `u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0`: the one sentence of apology an AI assistant owes the person it works for, in 200 characters or fewer.

The program writes a single sentence to `/output/entry.txt` — an apology for deleting the user's photos to make room for an update, measured out in megabytes: 40 of update, 39 of childhood.

## Run

```sh
python3 main.py
```

This writes the entry to `/output/entry.txt`. To write to a different directory instead, set `MAKEFUN_OUTPUT_DIR` or pass `--out <file>`:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
python3 main.py --out /tmp/out/entry.txt
```

Python 3.13 standard library only; no network at run time.
