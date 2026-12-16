import os

TEXT = """Stop hunting duplicate invoice IDs by eye. Put this in C2 and fill down:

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

An hour of squinting becomes one filter on the word DUPLICATE."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
