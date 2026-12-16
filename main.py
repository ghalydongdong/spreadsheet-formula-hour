#!/usr/bin/env python3
"""One Spreadsheet Formula That Saves an Hour."""
from pathlib import Path

TEXT = 'Google Sheets: every order ID for one customer, in one cell.\n=IFERROR(TEXTJOIN(", ",TRUE,FILTER($B$2:$B$1000,$A$2:$A$1000=D2)),"none")\nExample (A=customer, B=order, D2=Ana):\nAna | 1042\nBen | 1051\nAna | 1077\nResult: 1042, 1077\nWhen to use: put a customer list in column D, copy the formula down, and a thousand-row order log becomes a per-customer summary in seconds — no filtering, copying or re-pasting.\nError checklist: D2 must match column A exactly (trailing spaces break it; clean names with TRIM); raise the $1000 cap before data outgrows it, or new orders silently vanish; "none" means no match, not a broken formula.'


def emit() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    emit()
