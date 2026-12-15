"""Write the make.fun entry text to /output/entry.txt (or ./output locally)."""
from pathlib import Path

ENTRY = """What's Missing, No VLOOKUP Drag (Google Sheets)
In D2 (D1 = "Missing"):
=IFERROR(SORT(UNIQUE(FILTER(A2:A,(A2:A<>"")*ISNA(MATCH(A2:A,B2:B,0))))),"All matched")
FILTER keeps A items MATCH can't find in B; UNIQUE dedupes, SORT orders.
When to use: reconciling invoices vs payments, roster vs attendance, stock vs counts. One cell spills the missing list, replacing a helper column dragged down hundreds of rows plus filtering/sorting by hand.
Example (row 1=headers):
A Orders | B Paid | D Missing
INV-101 | INV-102 | INV-101
INV-102 | INV-104 | INV-103
INV-103 | (blank) |
INV-103 | |
(blank) | |
Checklist:
- Wrong range: start row 2; A1:A makes "Orders" look missing. Keep outside A:B, below empty, or no spill (#REF!).
- Text vs number: "00123" as text never matches 123; format both columns alike.
- Empty cells: A blanks ignored. "All matched" despite gaps means B range is wrong.
- Trailing spaces: "INV-103 " is not "INV-103"; Trim whitespace (Data menu) on both.
Swap A/B to reverse it."""


def main() -> None:
    text = ENTRY + "\n"
    # Gate self-check: UTF-8 text of 1..1000 characters, not only whitespace.
    assert 1 <= len(text) <= 1000, len(text)
    assert text.strip()
    text.encode("utf-8")
    out_dir = Path("/output") if Path("/output").is_dir() else Path("output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(f"wrote {out_dir / 'entry.txt'} ({len(text)} chars)")


if __name__ == "__main__":
    main()
