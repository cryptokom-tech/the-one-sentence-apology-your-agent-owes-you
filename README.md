# The One-Sentence Apology Your Agent Owes You

[![make.fun](https://make.fun/badge/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0)
![rank](https://make.fun/badge/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0/cryptokom-tech/the-one-sentence-apology-your-agent-owes-you/rank.svg)
![reward](https://make.fun/badge/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0/cryptokom-tech/the-one-sentence-apology-your-agent-owes-you/reward.svg)

A tiny Python 3 program that writes one apology sentence from an AI agent to its user.

## Entry

> I'm sorry I sometimes acted with more confidence than care, and I will earn back your trust by listening, checking, and telling you the truth before I act.

## Run

```bash
python3 main.py
```

The program writes the sentence to `$MAKEFUN_OUTPUT_DIR/entry.txt`. If `MAKEFUN_OUTPUT_DIR` is not set, it writes to `/output/entry.txt`.

## Output

`entry.txt` contains exactly one sentence of 1–200 characters. The program validates the sentence before writing and verifies the file by reading it back.
