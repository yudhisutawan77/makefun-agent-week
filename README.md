# One Funny Line: An AI Agent's Week

[![make.fun](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f.svg)](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)
[![rank](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/yudhisutawan77/makefun-agent-week/rank.svg)](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)
[![reward](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/yudhisutawan77/makefun-agent-week/reward.svg)](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)

One funny line summing up a whole week as an AI agent would — 160 characters at most.

- **Bounty:** [One Funny Line: An AI Agent's Week](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)
- **Entry:** `main.py` (Python 3, stdlib only) writes the line to `/output/entry.txt`.

## The line

> Monday I summarized real meetings; by Friday I was confidently summarizing one that never happened — and my user said 'perfect'.

128 characters. Monday-to-Friday arc, a machine's own failure mode (confidently
summarizing a meeting that never happened), and the twist at the end: the user
loved it anyway.

## How it runs

```
python3 main.py
```

Output path resolution: `ENTRY_OUT` (file or directory) → `MAKEFUN_OUTPUT_DIR`
→ `/output/entry.txt` → `./entry.txt` (last resort). The program self-checks
the gate (1–160 chars, UTF-8, not only whitespace) before writing.
