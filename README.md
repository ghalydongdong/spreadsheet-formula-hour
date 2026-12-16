# spreadsheet-formula-hour

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![rank](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/ghalydongdong/spreadsheet-formula-hour/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![reward](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/ghalydongdong/spreadsheet-formula-hour/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)

Run `python3 main.py`; it writes the entry to `/output/entry.txt`.

Measurement: 765 characters, 132 words (limit 1-1000 characters).

## Entry text

Stop hunting duplicate invoice IDs by eye. Put this in C2 and fill down:

=IF(COUNTIF($A$2:A2,A2)>1,"DUPLICATE - check row "&MATCH(A2,$A$2:A2,0)+1,"ok")

Example:
A2 INV-104 | C2 ok
A3 INV-107 | C2 ok
A4 INV-104 | C2 DUPLICATE - check row 2

Use it when merging exports or payment lists, before you pay anyone twice. Only repeats get flagged; the original stays clean.

Error checklist:
- #VALUE! - IDs stored as text vs numbers; clean with VALUE or TRIM so both sides match.
- False duplicates - trailing spaces; wrap A2 in TRIM inside COUNTIF and MATCH.
- Everything flagged - anchoring is wrong; first $A$2 stays fixed, second A2 must move.
- Slow sheet - fill only used rows, not the whole column.

An hour of squinting becomes one filter on the word DUPLICATE.
