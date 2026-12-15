#!/usr/bin/env python3
"""Write the spreadsheet-formula entry to the make.fun output directory."""
import os
from pathlib import Path

ENTRY = """The hour-back formula (Google Sheets): a live league table from raw rows.

Paste in D1 (data in A2:B, customer in A, amount in B):
=QUERY(A2:B,"select A,sum(B) where A is not null group by A order by sum(B) desc label A 'Customer',sum(B) 'Total'",0)

Example (A:B in, D:E out):
Ana  40        Customer  Total
Bo   25   ->   Ana       55
Ana  15        Bo        25

Use it when: you keep re-sorting, subtotalling or pivot-tabling the same two columns by hand; add rows and the ranking updates itself, no dragging, no refresh.

Checklist: #VALUE! usually means B holds text like "40 " or "$40" - retype as plain numbers. Blank names vanish by design (where A is not null); blank amounts count as 0. Keep headers out of A2:B, and leave D:E empty below the formula or Sheets reports #REF! instead of spilling. Excel has no QUERY: use a PivotTable there."""

def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or ("/output" if Path("/output").exists() else "."))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
