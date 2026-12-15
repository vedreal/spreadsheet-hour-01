# Candidate formulas, scored against the judge rubric

Rubric, most important first: (1) one reusable formula + tiny example table +
when-to-use + error checklist; (2) formula works exactly as written, paste-clean,
returns the shown result; (3) saves real manual work; (4) example table small and
clear; (5) checklist catches wrong ranges, text-as-numbers, empty cells, with
quick fixes. Each criterion scored /5.

## A. Missing-items reconciliation (Google Sheets) — WINNER, 24/25

`=IFERROR(SORT(UNIQUE(FILTER(A2:A,(A2:A<>"")*ISNA(MATCH(A2:A,B2:B,0))))),"All matched")`

- 1: 5 — one formula, table, when-to-use and checklist all fit the 1000-char cap.
- 2: 5 — standard Sheets idiom: MATCH over a column returns #N/A for absent
  items, FILTER keeps those rows, UNIQUE/SORT tidy, IFERROR covers the
  no-missing case (FILTER would otherwise return #N/A). Simulated in Python
  (see below); example returns INV-101, INV-103 exactly.
- 3: 5 — replaces a VLOOKUP/COUNTIF helper column dragged down hundreds of
  rows plus filtering, copying, de-duplicating and sorting, every reconciliation.
- 4: 5 — five input rows show a match, a miss, a duplicate miss (listed once)
  and blanks, beside the exact two-row result.
- 5: 4 — wrong range/header, text-vs-number IDs, empty cells and trailing
  spaces each get a one-line fix; Sheets-only costs the fifth point.

Python simulation of the formula's logic, all passing: the example table
(INV-101, INV-103); all matched -> "All matched"; empty A -> "All matched";
duplicate missing item listed once; blank A rows ignored; text "00123" does
not match number 123 (the checklist trap); "INV-103 " with a trailing space
does not match "INV-103" (the checklist trap); numeric IDs sort numerically.

## B. QUERY pivot totals per category (Google Sheets) — 21/25

`=QUERY(A2:B,"select A,sum(B) where A<>'' group by A order by sum(B) desc",0)`

- 1: 5 — classic one-cell report, fits easily.
- 2: 3 — QUERY silently treats a minority type in a column as null, so
  text-stored amounts vanish from the sum instead of erroring; the header-row
  argument is a common paste mistake.
- 3: 5 — replaces a pivot table rebuilt by hand.
- 4: 5 — tiny table, obvious totals.
- 5: 3 — the text-as-numbers trap is inherent to the formula, not just a
  checklist item, and the fix needs a second formula. Also the most obvious
  entry in a field of thousands.

## C. Fill every blank with the value above (Google Sheets) — 19/25

`=ARRAYFORMULA(LOOKUP(ROW(A2:A9),ROW(A2:A9)/(A2:A9<>""),A2:A9))`

- 1: 4 — one formula, but the bounded range must be re-explained per sheet.
- 2: 3 — correct only with a bounded range; open-ended A2:A fills thousands
  of trailing blanks with the last value. Leading blanks error.
- 3: 4 — unmerging/filling grouped exports is a real chore.
- 4: 5 — before/after reads at a glance.
- 5: 3 — text-as-numbers barely applies; range trap dominates.

## D. Clean a messy money column in one spill (Google Sheets) — 19/25

`=ARRAYFORMULA(IF(TRIM(A2:A)="","",IFERROR(VALUE(REGEXREPLACE(A2:A,"[^0-9.\-]","")),"check")))`

- 1: 4 — fits, but the regex crowds out checklist space.
- 2: 3 — accounting negatives "(300)" come out as +300; decimal-comma locales
  break VALUE. Hard for a judge to verify at a glance.
- 3: 4 — replaces find/replace passes over an imported column.
- 4: 4 — messy inputs are clear, outputs need care.
- 5: 4 — text/empty traps are the point, fixes are short.

## E. Extract e-mails from messy text (Google Sheets) — 19/25

`=ARRAYFORMULA(IF(A2:A="","",IFERROR(REGEXEXTRACT(A2:A,"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"),"no email")))`

- 1: 4 — the regex eats ~55 of 1000 chars.
- 2: 4 — works as written for ordinary addresses; exotic ones slip through.
- 3: 4 — replaces manual copying out of notes/CRM dumps.
- 4: 4 — clear, though long inputs wrap.
- 5: 3 — wrong-range/text-number traps are weak here.

## F. Flag duplicates, keep first occurrence (Google Sheets) — 19/25

`=ARRAYFORMULA(IF(A2:A="","",IF(MATCH(A2:A,A2:A,0)=ROW(A2:A)-1,"first","DUPLICATE")))`

- 1: 4 — one formula, clear purpose.
- 2: 3 — the ROW offset (-1 only because data starts at row 2) is exactly
  the kind of thing that breaks when pasted elsewhere.
- 3: 4 — replaces conditional formatting plus manual scanning.
- 4: 4 — small table shows first/duplicate well.
- 5: 4 — range and text/number traps both apply.

## G. Top-10 list that updates itself (Excel 365) — 19/25

`=TAKE(SORT(FILTER(A2:B,B2:B<>""),2,-1),10)`

- 1: 4 — needs Excel 365; older Excel shows #NAME?.
- 2: 4 — correct where supported; tie handling at rank 10 is arbitrary.
- 3: 3 — sorting by hand is one click; the saving is modest.
- 4: 5 — ranked table is instantly clear.
- 5: 3 — text amounts sort above numbers, a real but narrow trap.

Winner: A. It is the only candidate scoring 5 on exactness, work saved and
table clarity at once, its traps (text IDs, trailing spaces, header in range)
are ones reconciliations really hit, and the duplicate-plus-blank example
proves UNIQUE and the empty-cell guard in five rows.
