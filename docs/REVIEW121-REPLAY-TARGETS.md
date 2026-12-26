# Review 121: replication targets and expected output (frozen before import)

This file and `review121/ledger121.hbp` are committed before the Review 121 program, test, workflow or note is in this repository. CI checks that order.

## Classification, fixed before import

| Class | Atlas node | Rule |
|---|---|---|
| **CORRECTION OF THIS AUTHOR'S OWN ARITHMETIC**. Review 118 published a count of the audit's serious items that is short by one, in the review whose subject was a miscount | `YM4-LEDGER-R121` | Status DRAFT_CHECKED. Its scope must say that **nothing in Reviews 118, 119 or 120 moves except that count**, that **the withdrawal of Review 117's closing claim stands and is if anything stronger**, and that **the findings file is outside both repositories, so its line numbers are a stated pointer and not certified here**. **No status promotion**; `YM4-LANDING-R94` and `YM4-BRIDGE-R89` stay CONDITIONAL and the checked homogeneous endpoint stays at **beta <= 17/50** |

**How this was found.** By the author, re-reading the findings file after Reviews 118, 119 and 120 were merged, to check that every item was in fact closed.

**Review level.** Written by an AI and checked by the same AI. No human review and no external review are recorded.

**Classification, fixed before import.** This is a correction of a count. It does not advance the open question.

## Bytes to be imported

| File | SHA-256 |
|---|---|
| `review121/ledger121.py` | `cf5f105edce22cb94155deb6a5412eb27e8aabf34743293adc4e323149660e55` |

## Expected output

| Output | SHA-256 |
|---|---|
| `review121/ledger121.hbp` | `f1e528c5c60b3cffab0c7f2289104b3db81449dda591d1a0640e47d8abd6019a` |

`-O` is byte-identical. No division operator and no rational-number library.

## The error

Review 118 was registered with

```
B5|review_117_receipt_last_of_the_audit_open_items=WITHDRAWN
  |serious_items_in_the_findings_on_105_106_107=6|closed_by_review_117=1|remaining=5
```

The findings file carries **seven** serious items, not six. Review 117 closed one and **six** remained — which is the number reported when the error in Review 117 was found, and the number Reviews 118, 119 and 120 then closed. The atlas line for those three reviews carries the same error as `closed_here=5`.

## E1 — the ledger

| findings line | concerns | closed by | under | heading |
|---|---|---|---|---|
| 78 | Review 105 | **Review 120** | D1–D4 | "the requirement no longer carries `N` at all" is false |
| 111 | Review 105 | **Review 117** | J2 | the level sum is truncated and the tail is never bounded |
| 280 | Review 106 | **Review 119** | C1, C2 | V0 applied twice: the second hypothesis is assumed |
| 305 | Review 106 | **Review 119** | C3 | the `O(eps^2)` term is asymptotic and not load-bearing |
| 338 | Review 106 | **Review 119** | C4 | the receipt asserts a step the program never performs |
| 443 | Review 107 | **Review 118** | B4 | W2's premise contradicts W1 |
| 501 | Review 107 | **Review 118** | B1–B3 | (B1) is checked at level 1 and nowhere else |

The program certifies that every item is listed once, in file order, with exactly one closing review; that the per-closer counts are 1, 2, 3, 1 and the per-source counts 2, 3, 2; and that the totals add up both ways — `7 = 1 + 6` and `7 = 1 + 2 + 3 + 1`.

## E2 — the withdrawal

Review 118's `6, 1, 5` are withdrawn for `7, 1, 6`, and the atlas `closed_here=5` for `6`. **Nothing else in Reviews 118, 119 or 120 moves** — no theorem, no measurement, no control, no other receipt figure. The withdrawal of Review 117's claim to have closed them all **stands**, and is if anything stronger: one more item was open than Review 118 recorded.

**Review 118's frozen receipt is not rewritten.** The correction stands beside it, as Review 112 stands beside Review 111, Review 116 beside Review 106, and Review 118 beside Review 117.

## E3 — what is and is not certified

After this review the findings file on Reviews 105, 106 and 107 has **no open serious item**. That is a statement about **that file** and nothing else. It does not say Reviews 105 to 107 are correct, and it does not move the open question.

**The findings file is outside both repositories.** Its line numbers are therefore a **stated pointer, not certified here**; what this program certifies is the arithmetic and the partition.

## Negative controls

Ten, all rejected.

| Control | What it claims |
|---|---|
| `PUBLISHED_COUNT_WAS_RIGHT` | Review 118's six was correct |
| `AN_ITEM_COUNTED_TWICE` | the ledger may repeat an item |
| `REVIEW_117_CLOSED_MORE_THAN_ONE` | Review 117 closed two items |
| `AN_ITEM_WITHOUT_A_CLOSER` | an item may be left open |
| `COUNTS_DO_NOT_ADD_UP` | the parts need not sum to the whole |
| `LEDGER_OUT_OF_FILE_ORDER` | the ledger need not follow the file |
| `A_REVIEW_OUTSIDE_THE_CHAIN_CLOSES_AN_ITEM` | any review may close an item |
| `THE_WITHDRAWAL_ITSELF_IS_WITHDRAWN` | Review 117's closing claim stands after all |
| `A_CLOSER_TAKES_AN_EXTRA_ITEM` | Review 118 closes three items |
| `AN_ITEM_MOVED_TO_ANOTHER_SOURCE_REVIEW` | the item at line 443 concerns Review 106 |

Six source mutations are replayed by the test, all caught. **Two earlier mutations were not caught and exposed real gaps in this program** — the per-closer and per-source counts were unasserted, so an item could be moved between reviews without the ledger noticing. Both are now pinned. A third, changing a findings line number, is **recorded as uncertifiable rather than counted**: the file is not in this repository and the program cannot read it.
