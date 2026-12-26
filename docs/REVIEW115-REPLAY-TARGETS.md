# Review 115: replication targets and expected output (frozen before import)

This file and `review115/blind115.hbp` are committed before the Review 115 program, test, workflow or note is in this repository. CI checks that order.

## Classification, fixed before import

| Class | Atlas node | Rule |
|---|---|---|
| **AUDIT RESULT**, companion to Review 113. Two certificates are **blind** - their verdicts do not move when the thing they witness moves - and the determinant recursion Review 114 left queued is made load-bearing | `YM4-BLIND-R115` | Status DRAFT_CHECKED. Its scope must say that **no theorem is withdrawn**, that **Lemma J0 is true** and **Review 97's identity is correct**, that what changes is **what those receipts mean**, and that it **does not advance the open question**. **No status promotion**; `YM4-LANDING-R94` and `YM4-BRIDGE-R89` stay CONDITIONAL and the checked homogeneous endpoint stays at **beta <= 17/50** |

**How these were found.** By an adversarial agent review of Reviews 94 to 102, not by the author.

**Review level.** Written by an AI, checked by the same AI, prompted by a different AI reading the work cold. No human review and no external review are recorded.

## Bytes to be imported

| File | SHA-256 |
|---|---|
| `review115/blind115.py` | `ec918bf7af3f7f3655d7d5e475a15a1fb6d0484a775d9d658be3884a4efa165d` |

## Expected output

| Output | SHA-256 |
|---|---|
| `review115/blind115.hbp` | `d4b765b64613d7caecddd7aa2acc9458885a0540af46fba51b7d0114073927ae` |

`-O` is byte-identical. The program uses **no division operator and no rational-number library**.

## The two tests, side by side

| | Review 113 | Review 115 |
|---|---|---|
| applies to | a **control** - a corruption the program should reject | a **certificate** - a check the program should pass |
| the test | it is **vacuous** if it fires on untampered input | it is **blind** if its verdict does not move when what it witnesses moves |
| found | seven, across four reviews | two, across two reviews |

## What is found

| Item | Where | Finding |
|---|---|---|
| the second of `routes=2` | Review 97 | never reads the geometric mean; over 150 pairs the first route's verdict moved **43** times and the second's **0** |
| `lemma_j0`, `instances=851` | Review 102 | checks trace log-convexity, which holds for **every** real symmetric matrix by Cauchy-Schwarz at even powers; it passed on all 150 instances here, including the 150 where the hypothesis it claims to witness fails |
| the determinant of Review 114 | Review 114 | cross-checked against the Leibniz expansion; the flattened sign is now caught **58 of 60** times, against **0 of any** before |

## Mutations

Eight run, **all eight caught**. None had to be recorded as non-discriminating.
