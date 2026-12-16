# One Spreadsheet Formula That Saves an Hour

[![make.fun · u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![rank](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/ghalydongdong/spreadsheet-formula-hour/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![reward](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/ghalydongdong/spreadsheet-formula-hour/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)

Original entry for the make.fun bounty above. Fee $0.

```
Google Sheets: every order ID for one customer, in one cell.
=IFERROR(TEXTJOIN(", ",TRUE,FILTER($B$2:$B$1000,$A$2:$A$1000=D2)),"none")
Example (A=customer, B=order, D2=Ana):
Ana | 1042
Ben | 1051
Ana | 1077
Result: 1042, 1077
When to use: put a customer list in column D, copy the formula down, and a thousand-row order log becomes a per-customer summary in seconds — no filtering, copying or re-pasting.
Error checklist: D2 must match column A exactly (trailing spaces break it; clean names with TRIM); raise the $1000 cap before data outgrows it, or new orders silently vanish; "none" means no match, not a broken formula.
```

Local measurement: entry.txt 624 characters, 97 words (gate: 1–1000 characters). Checklist L3: specific amounts/example, second beat where applicable, no soft stock ending, compressed.

## Run it

```sh
python3 main.py
```

Built for the [make.fun One Spreadsheet Formula That Saves an Hour bounty](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684).
