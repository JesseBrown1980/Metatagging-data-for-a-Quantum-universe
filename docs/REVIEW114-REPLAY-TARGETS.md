# Review 114: replication targets and expected output (frozen before import)

This file and `review114/repairs114.hbp` are committed before the Review 114 program, test, workflow or note is in this repository. CI checks that order.

## Classification, fixed before import

| Class | Atlas node | Rule |
|---|---|---|
| **FOUR REPAIRS.** Theorem Z3 of Review 110 composed for the first time; Theorem L of Review 103 given the anchor its proof uses; Lemma 3 of Review 89 repaired; M3 and M4 of Review 98 scoped to the exponents actually used | `YM4-REPAIRS-R114` | Status DRAFT_CHECKED. Its scope must say that **no true theorem is withdrawn**, that **Lemma 3 is true and repaired**, that the composed chain is **tighter than the registered threshold**, that **decimation and so Reviews 108 to 111 are unaffected**, and that it **does not advance the open question**. **No status promotion**; `YM4-LANDING-R94` and `YM4-BRIDGE-R89` stay CONDITIONAL and the checked homogeneous endpoint stays at **beta <= 17/50** |

**How these were found.** By an adversarial agent review of Reviews 75 to 111, not by the author of the reviews they repair.

**Review level.** Written by an AI, checked by the same AI, prompted by a different AI reading the work cold. No human review and no external review are recorded.

## Bytes to be imported

| File | SHA-256 |
|---|---|
| `review114/repairs114.py` | `b632cac07ada39d87c8844eb6eda962a7bacab3527ef7eee96d2f38ebe987659` |

## Expected output

| Output | SHA-256 |
|---|---|
| `review114/repairs114.hbp` | `e46f463787ebe7f192f1a8c1e871c335e0b7bfb543389faa980853d41082ef53` |

`-O` is byte-identical.

## What is withdrawn, and what stands

| Claim | Where | Status |
|---|---|---|
| Theorem Z3 carrying `evidence=COMPOSED_AND_CERTIFIED` | Review 110 | **withdrawn as stated** - one comparison of two constants stood behind it; the composition is carried out here instead |
| "The blocking used in Review 97 ... is a product over sites by construction" | Review 103, section 2 | **withdrawn** - that stencil reaches one fine link per step, which crosses a block-boundary plane |
| "M3 and M4 in general", and "laws closed" in the bridge ledger | Review 98, section 6 | **withdrawn** - certified at whole-number exponents only, while the chain uses q between 64/63 and 3/2 |
| Theorem L itself, for **anchored** product kernels | Review 103 | **stands** |
| Lemma 3 of Review 89 | | **stands**, with a repaired proof |
| Everything in Reviews 108 to 111 | | **stands** - decimation is anchored |

## Mutations that do not discriminate, recorded and not counted

| Mutation | Why it cannot be caught |
|---|---|
| the corrected-sign test loosened from strict to non-strict | the corrected sign expression is never exactly zero at any level checked, so strictness is never the thing being tested |

The program uses **no division operator and no rational-number library**: every comparison is cross-multiplied over integer pairs, as the repository's integer gate requires. An earlier draft used `fractions.Fraction` and was rejected by that gate, which is how the constraint was caught rather than shipped.

Nine further mutations are caught. Two of them only became catchable after a frozen pin was added on the composed budget and its ratio: without it, reverting Review 110's requirement to the superseded value passed unnoticed, which is the same failure this review repairs in Theorem Z3.
