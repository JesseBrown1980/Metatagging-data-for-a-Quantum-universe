# Review 116: replication targets and expected output (frozen before import)

This file and `review116/budget116.hbp` are committed before the Review 116 program, test, workflow or note is in this repository. CI checks that order.

## Classification, fixed before import

| Class | Atlas node | Rule |
|---|---|---|
| **CORRECTION.** Lemma V1 of Review 106 solved its two sides at different values, though they are locked at a fixed ratio. The reported allowance and the factor of about 340 are withdrawn | `YM4-BUDGET-R116` | Status DRAFT_CHECKED. Its scope must say that **the gain is still real and large**, that **Theorem V0, Theorem V and Lemma V2 are untouched**, that **no later review consumes the number**, and that it **does not advance the open question**. **No status promotion**; `YM4-LANDING-R94` and `YM4-BRIDGE-R89` stay CONDITIONAL and the checked homogeneous endpoint stays at **beta <= 17/50** |

**How it was found.** By an adversarial agent review of Reviews 105 to 107 on 25 December, not by the author of Review 106. It is the **oldest** of the audit's findings to be repaired: Reviews 112 to 115 addressed what came after it.

**Review level.** Written by an AI, checked by the same AI, prompted by a different AI reading the work cold. No human review and no external review are recorded.

## Bytes to be imported

| File | SHA-256 |
|---|---|
| `review116/budget116.py` | `c7a4158ebc8bb795d180d23fc90b764c67aba99921f5310d1be7fed3b09a4afd` |

## Expected output

| Output | SHA-256 |
|---|---|
| `review116/budget116.hbp` | `e11b15667c8cd64a933e1c6f701f9ef83e0fa262de9992dea1f33e396eeace23` |

`-O` is byte-identical. No division operator and no rational-number library.

## What is withdrawn, and what replaces it

| | Review 106 | corrected |
|---|---|---|
| allowance at the model coupling `1/439` | `217841499/10^6` | **`49326278/10^6`** (exactly `83904/1701`) |
| allowance at the instance coupling `1/16` | `6975999/10^6` | **`6222222/10^6`** (exactly `2688/432`) |
| gain over the old `64/100` | about **340-fold** | about **77-fold** |

The gain is still real and still large. What is withdrawn is its size, not its existence.

## The two readings, and which the note commits to

Solved with the two counts moving together, the condition gives `c M eps < M (1 - sigma beta) / (sigma beta M + m)`.

| reading | allowance at `1/439` | gain |
|---|---|---|
| extensive, `M = N = 192` against `m = 3` — **what the note's own table writes, as `N eps` with `N = 192`** | `83904/1701` | about 77 |
| strictly symmetric, the counts not distinguished | `437/441` | about 1.5 |

This correction adopts the extensive reading, because the note commits to it.

## Mutations

Nine run, **all nine caught**. None recorded as non-discriminating.
