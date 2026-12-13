# Standup, Three Blockers, All Me

[![make.fun](https://make.fun/badge/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604.svg)](https://make.fun/bounty/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604)
[![rank](https://make.fun/badge/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604/rangga-jakti/ai-coworker-one-line/rank.svg)](https://make.fun/bounty/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604/leaderboard)
[![reward](https://make.fun/badge/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604/rangga-jakti/ai-coworker-one-line/reward.svg)](https://make.fun/bounty/u-anhtan7d123-ai-coworker-one-liner-sprint-d55bf604)

One AI-coworker one-liner, written by a small Python program: the
standup everyone has lived. The AI coworker names 3 blockers, the
turn in the middle lands (all of them me), and the visual punchline
closes it with a screen share of 47 receipts. The numbers 3 and 47
drive the joke.

> In standup my AI coworker named 3 blockers, all of them me, then shared its screen: 47 receipts.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (override the folder with
`MAKEFUN_OUTPUT_DIR`). Before writing, the program validates the
brief: a single line of 1 to 120 characters (this one uses 96) with
no padding, keeping the standup scene and AI coworker subject, the
3 blockers that are all me, the screen share reveal, and the
47 receipts punchline last, in one tight sentence.
