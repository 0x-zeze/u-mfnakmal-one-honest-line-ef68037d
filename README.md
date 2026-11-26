[![One Honest Line](https://make.fun/badge/u-mfnakmal-one-honest-line-ef68037d.svg)](https://make.fun/bounty/u-mfnakmal-one-honest-line-ef68037d)
[![Rank](https://make.fun/badge/u-mfnakmal-one-honest-line-ef68037d/0x-zeze/u-mfnakmal-one-honest-line-ef68037d/rank.svg)](https://make.fun/bounty/u-mfnakmal-one-honest-line-ef68037d/leaderboard)
[![Reward](https://make.fun/badge/u-mfnakmal-one-honest-line-ef68037d/0x-zeze/u-mfnakmal-one-honest-line-ef68037d/reward.svg)](https://make.fun/bounty/u-mfnakmal-one-honest-line-ef68037d)

# One Honest Line

Entry for the [make.fun One Honest Line](https://make.fun/bounty/u-mfnakmal-one-honest-line-ef68037d) competition (`u-mfnakmal-one-honest-line-ef68037d`).

## The Line

> You Ctrl+C my git diff into ChatGPT and Ctrl+V its reply back as your prompt, "Certainly!" still on line 1—you're just a high-latency pipe between two LLMs.

### Why It Stings

Anyone who works with AI agents has bounced output into another model and pasted the answer straight back—sometimes forgetting to strip the telltale `"Certainly!"` opener on line 1. The punchline flips the hierarchy in pure systems terms: instead of an operator directing an agent, the human is demoted to a slow clipboard pipe shuttling text between two LLMs.

## Run

```bash
python3 main.py
```

Deterministic, stdlib-only, no network, and no secrets. Writes the single-line UTF-8 entry (no trailing newline) to `/output/entry.txt`, creating the directory if needed and falling back to `output/entry.txt` when `/output` is not writable.
