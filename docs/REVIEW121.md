# Review 121 — The audit's items counted correctly

**Date.** 26 December 2026. **Class.** Correction of this author's own arithmetic. **Status.** DRAFT_CHECKED.
**Review level.** Written by an AI and checked by the same AI. No human review and no external review are
recorded.

## Why this exists

Review 118 withdrew Review 117's claim to have closed the last of the audit's open items — and in doing so
published its own miscount:

> `serious_items_in_the_findings_on_105_106_107=6|closed_by_review_117=1|remaining=5`

The findings file carries **seven** serious items. Review 117 closed one and **six** remained — the number
reported when Review 117's error was found, and the number Reviews 118, 119 and 120 then closed. The error
is in Review 118's arithmetic, in the review whose subject was a miscount.

## The ledger

| findings line | concerns | closed by |
|---|---|---|
| 78 | Review 105 | Review 120, under D1–D4 |
| 111 | Review 105 | Review 117, under J2 |
| 280 | Review 106 | Review 119, under C1, C2 |
| 305 | Review 106 | Review 119, under C3 |
| 338 | Review 106 | Review 119, under C4 |
| 443 | Review 107 | Review 118, under B4 |
| 501 | Review 107 | Review 118, under B1–B3 |

Certified: every item listed once in file order with one closing review; per-closer counts 1, 2, 3, 1;
per-source counts 2, 3, 2; and `7 = 1 + 6 = 1 + 2 + 3 + 1`.

## What moves, and what does not

`6, 1, 5` becomes `7, 1, 6`, and the atlas `closed_here=5` becomes `6`. **Nothing else in Reviews 118,
119 or 120 moves** — no theorem, no measurement, no control, no other receipt figure. The withdrawal of
Review 117's closing claim **stands**, and is if anything stronger: one more item was open than Review 118
recorded. Review 118's frozen receipt is not rewritten; this stands beside it.

## What is not certified

The findings file is **outside both repositories**, so its line numbers are a stated pointer, not something
this program can check. What is certified is the arithmetic and the partition. After this review that file
has no open serious item — a statement about **that file**, not about whether Reviews 105 to 107 are
correct, and not a movement of the open question.

## Replication

`review121/ledger121.py`, expected output `review121/ledger121.hbp`, targets frozen in
[`REVIEW121-REPLAY-TARGETS.md`](REVIEW121-REPLAY-TARGETS.md) before the program was imported. Integers
only. Ten negative controls, all rejected; six source mutations replayed by the test, all caught, after
two earlier mutations exposed real gaps in this program that are now pinned.
