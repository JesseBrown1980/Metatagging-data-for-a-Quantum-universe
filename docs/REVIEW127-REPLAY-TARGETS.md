# Review 127 — replay targets, fixed before import

**Classification, fixed before import: WRITTEN PROOF WITH CERTIFIED ARITHMETIC, ONE OBSTRUCTION, AND ERRATA
FOR REVIEW 126.** Post-exploration replication, not a prospective prediction: the programs were run before
these digests were fixed.

The argument was supplied by the operator on 27 December 2026 as an AI-written note and read here by a
second AI. No human review and no external review are recorded.

## What the receipts must say

* **G1, G2.** Closed surfaces through one face, sizes up to nine: 1, 4, 20, 24 of sizes 4, 6, 8, 9 at B = 2,
  and 4, 1 of sizes 6, 9 at B = 3, equal at T = 2 and T = 4, from every face of the cell with no symmetry
  reduction. Every closed set of size B² is the flat disk.
* **S1 to S4.** For β ≤ 1/27 and β ≤ 1/15, at B = 2 and 3, the whole blocked weight is within the tabulated
  relative error of the corrected disk product, and the box number is below 359/10000. All 17 probed
  couplings of Reviews 109 to 111 are covered. The decades of Review 110 are NOT proved by this.
* **N1.** One relative error for every representation is impossible: more than 2902/1000 against at most
  1151796/10^6 at n = 2^34. The 16 representations in use stay undecided.
* **E1 to E5.** Five corrections to statements in Review 126. No number of Review 126 changes.

The checked endpoint stays at β ≤ 17/50, no node changes status, and the continuum mass gap stays OPEN.
No division operator and no rational-number library appears in any program.

## Digests

| `review127/enum127.hbp` | `6b6507128bf3abfab45ade52844b97c73df627ea0bd9682da846e060aec6db29` |
| `review127/enum127.py` | `734076b59bebfc09f9f0f4f96bfccbee8cd423057601d90daca3bc0a7107873f` |
| `review127/sharp111d.hbp` | `5fa797ae1c477fe4a1197affad7b0da1d18c6a519344c53dd759a47f191ec331` |
| `review127/sharp111d.py` | `d69d1a87db76ff913fb93bc8fc4f694bc6aeb1b1de6c13e04a5549cbf6b9456a` |
| `review127/whole127.hbp` | `b2d50da8f177b4ef863039c457b7ce389f1814c92869e28b848adf1188ef0235` |
| `review127/whole127.py` | `692c9fdce8bd93756c8a88623fb4acc200acd68e1cd63025e1f85a7e9c88c296` |

## Negative controls

Three and seven controls inside the two new programs, all rejected. Twelve source mutations and one receipt
tamper in the replay, all thirteen caught. A thirteenth mutation was tried and is recorded as
non-discriminating. A control never changes a passing run.
