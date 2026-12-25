# Review 113: replication targets and expected output (frozen before import)

This file and `review113/controls113.hbp` are committed before the Review 113 program, test, workflow or note is in this repository. CI checks that order.

## Classification, fixed before import

| Class | Atlas node | Rule |
|---|---|---|
| **AUDIT RESULT.** Seven controls across four reviews fire on untampered input, so they add nothing to a rejection count; five are replaced with controls that pass clean and fire tampered | `YM4-CONTROLS-R113` | Status DRAFT_CHECKED. Its scope must say that **no theorem is withdrawn**, that what changes is **the evidentiary weight those receipts claim**, that Review 96 matters most because **`YM4-LAWS-R98` depends on it**, and that it **does not advance the open question**. **No status promotion**; `YM4-LANDING-R94` stays CONDITIONAL and the checked homogeneous endpoint stays at **β ≤ 17/50** |

**How this was found.** By an adversarial agent review of Reviews 94 to 97, not by the author of those reviews. The agent was asked whether each control would still be rejected if the claim it guards were false.

**Review level.** Written by an AI, checked by the same AI, prompted by a different AI reading the work cold. No human review and no external review are recorded.

## Bytes to be imported

| File | SHA-256 |
|---|---|
| `review113/controls113.py` | `320f181276614ff1ae5aa891ce703ae860703d5860d871deb5722b5f3200957b` |

## Expected output

| Output | SHA-256 |
|---|---|
| `review113/controls113.hbp` | `a6e9d52ed0dd2a48a03f8d539d00c95b29e469bc6a4dc9508fc9d13c9e53c63e` |

`-O` is byte-identical.

## The seven, and what each actually tests

| Review | control | what its condition reduces to | kind |
|---|---|---|---|
| 96 | `perturbed_gram` | `det(true Gram) + Tr X² ≥ 0`, both terms non-negative | theorem restated |
| 96 | `reversed_power_sum` | `(Σλ²)² ≥ Σλ⁴` for a positive semidefinite matrix | theorem restated |
| 96 | `am_gm_direction` | `70 ≤ 74` | arithmetic constant |
| 94 | `reversed_jensen` | `right > right`, since `slack = left − right` | cannot depend on the claim |
| 94 | `wrong_box_size` | the comparison never reaches the function it means to test | cannot depend on the claim |
| 95 | `identity_plus_one` | `p ≡ 0 ⇒ p + 1 ≢ 0` | arithmetic constant |
| 99 | `x_not_equal_x` | `x ≠ x` is false for every integer | arithmetic constant |

## Mutations that do not discriminate, recorded and not counted

| Mutation | Why it cannot be caught |
|---|---|
| moving `SEED` | every claim here is universal over the input, not a property of one sample; a result that moved with the seed would be the defect, so this mutation passing is the intended behaviour and not a gap |

Seven further mutations are caught, including two that exposed weak corruptions in the replacements themselves: scaling the true Gram off-diagonal is blind whenever the two matrices are Frobenius-orthogonal, and understating the dimension in the power-sum bound is blind whenever one eigenvalue dominates. Both were replaced with corruptions that bite on every input, and the reason is recorded in the program.
