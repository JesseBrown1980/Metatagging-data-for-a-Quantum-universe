# Review 113 — the controls that cannot fail

**Class: audit result.** It withdraws no theorem and closes nothing. What it changes is the
evidentiary weight that four reviews' receipts claim for themselves.

**How this was found.** By an adversarial agent review of Reviews 94 to 97, not by the author of those
reviews. The agent was asked, for each control, whether it would still be rejected if the claim it
guards were false.

## 1. E1 — what makes a control worth counting

A control in this project is a deliberate corruption together with the expectation that the program
rejects it, and a receipt reports how many were rejected. That count is worth exactly what the
controls are worth. The test is one line:

> **A control is vacuous if its firing condition is already satisfied by untampered input.**

A vacuous control fires whether or not the thing it guards is broken, so it contributes nothing.

## 2. E2 — seven vacuous controls across four reviews

Each is reproduced here exactly as its review runs it, and each fires on untampered input in all 240
cases — 1680 firings, none of which caught anything.

| Review | control | what its condition reduces to |
|---|---|---|
| 96 | `perturbed_gram` | `det(true Gram) + Tr X² ≥ 0` — both terms non-negative |
| 96 | `reversed_power_sum` | `(Σλ²)² ≥ Σλ⁴` for a positive semidefinite matrix |
| 96 | `am_gm_direction` | `70 ≤ 74` |
| 94 | `reversed_jensen` | `right > right`, because `slack = left − right` |
| 94 | `wrong_box_size` | the comparison never reaches the function it means to test |
| 95 | `identity_plus_one` | `p ≡ 0` implies `p + 1 ≢ 0` |
| 99 | `x_not_equal_x` | `x ≠ x` is false for every integer |

Three kinds. **Arithmetic constants** hold with no reference to any data. **Theorems restated** make
the "corruption" a true statement about every admissible input — `perturbed_gram` adds `1` to a Gram
diagonal, which makes the matrix *more* positive, and then reports the determinant staying non-negative
as a rejection. **Conditions that cannot depend on the claim** are the subtlest: `reversed_jensen`
compares a quantity with itself.

The sharpest is `perturbed_gram`, because it is an acceptance written down as a rejection, and because
Review 96 is the only one of the four with a dependant — `YM4-LAWS-R98` lists it.

## 3. E3 — five replacements that bite

Each passes on untampered input and fires on tampered input, in all 240 cases: 1200 clean passes and
1200 tampered firings.

| replaces | the replacement fires when | the corruption |
|---|---|---|
| `perturbed_gram` | the Frobenius Gram fails to be positive semidefinite | off-diagonal set to `Tr X² + Tr Y²` |
| `reversed_power_sum` | `n·Tr T⁴ < (Tr T²)²`, the sharp bound | the second power sum doubled |
| `am_gm_direction` | the claimed direction of `2pq` against `p² + q²` is violated | the direction reversed |
| `reversed_jensen` | the arithmetic side falls below the geometric side | the two sides exchanged |
| `x_not_equal_x` | a value fails to equal one it was built to equal | one added |

**Two of these replacements were themselves wrong on the first attempt**, and the reasons are recorded
in the program because they are the same failure in miniature. Scaling the true Gram off-diagonal is
blind whenever the two matrices are Frobenius-orthogonal, where that entry is zero. Understating the
dimension in the power-sum bound is blind whenever one eigenvalue dominates, because `(Tr T²)²` and
`Tr T⁴` then agree to leading order — blind on exactly the matrices that matter. Both were replaced
with corruptions that bite on every input.

## 4. E4 — what is not repaired here

* `wrong_box_size` needs Review 94's identity actually called at the wrong box size;
* `identity_plus_one` needs Review 95's telescoping coefficient mutated;
* Review 97's "second independent route" is the first route raised to a power — identified by the
  audit, not demonstrated here;
* Review 102's Lemma J0 counter counts an inequality true for every symmetric matrix — identified by
  the audit, not demonstrated here.

Each needs its own review's machinery rather than this one's, and each is recorded so that the count
of known-vacuous controls is not quietly reduced to the ones that were convenient to fix.

## 5. Scope

* **No theorem is withdrawn.** The audit found all six matrix laws of Review 96 true and checked
  elementwise, Theorem D of Review 94 correct, and four of Review 95's five certificates genuine.
* What changes is what the rejection counts in those receipts mean. `rejected=6/6` in Review 96 is
  three real controls and three that cannot fail.
* The frozen receipts of Reviews 94, 95, 96 and 99 are **not rewritten**. They record what those
  programs printed on the day they were registered. This review is the correction that stands beside
  them.
* No status promotion. `YM4-LANDING-R94` stays CONDITIONAL, the checked homogeneous endpoint stays at
  **β ≤ 17/50**, and the continuum mass gap stays **OPEN**.
* Written by an AI and checked by the same AI, prompted by a different AI reading the work cold.
  **No second reviewer, no human review and no external review are recorded.**
