# Review 101: replication targets and expected output (frozen before import)

Date: 2026-12-24.

**Status: Post-exploration replication, not a prospective prediction.**

This file and `review101/bound101.hbp` are committed before the Review 101 program, test, workflow or note is in this repository. CI checks that order.

## Subject and class

**ERROR BOUND.** Theorem H: if `(1 − d) B ⪯ A ⪯ (1 + d) B` for positive semidefinite `A`, `B`, then `r⁻⁴ exp(e_B) ≤ exp(e_A) ≤ r⁴ exp(e_B)` with `r = (1 + d)/(1 − d)`, so `|e_A − e_B| ≤ 8d/(1 − d)`. **The bound does not grow with the volume of a time slice.** This answers the question Review 100 left open — how far the box number of a fitted model can be from the box number of the weight it was fitted to — in the transfer-matrix language. No status changes, and the checked homogeneous endpoint stays at **β ≤ 17/50**.

## Bytes to be imported

| File | SHA-256 |
|---|---|
| `review101/bound101.py` | `f8d54ee34470e474f691efd405a073056c5c698c66056b0f5cc233cc6ca1da84` |

## Frozen expected output

| Output | SHA-256 |
|---|---|
| `review101/bound101.hbp` | `ae05fb5ae962ecde4299d621b5f8810dac10223afb964abe348be678ffaaecdd` |

## Targets

**P1 (Theorem H).** 168 certified instances over sizes 2 to 6; for each, the **smallest** `d` on an exact rational grid for which the order of quadratic forms holds is found first, and only then is the bound checked. Largest distance needed 62/64; 118 of the 168 are within one eighth.

**P2 (the trace bounds).** `(1 − d)ⁿ Tr Bⁿ ≤ Tr Aⁿ ≤ (1 + d)ⁿ Tr Bⁿ` for `n = 1, 2, 3, 4`: 672 bounds, no violation.

**P3 (purity, in operator form).** `(Tr A²)² ≥ Tr A⁴` for every symmetric `A`, so every box number is at least zero: checked on 168 pairs. This is the transfer-operator form of the step Review 82 proves by hand.

**T1 (the tool).** The positive-semidefinite decomposition of Review 98 is used to certify the order of quadratic forms, on the two integer matrices `(q + p)B − qA` and `qA − (q − p)B`. No division, no solver, **no eigenvalues**.

**N1 (negative controls).** Six refusals: a distance outside the range; an operator whose fourth trace vanishes; the claim that the order holds below the smallest distance that works; a trace bound with the two sides exchanged; the claim that some symmetric operator has a box number below zero; and an indefinite matrix offered to the decomposition.

## Scope

- Theorem H needs a **time-local transfer representation** and **positivity** of the transfer operator. Both are hypotheses that Review 94 already asked for and that are not established for the real blocking.
- What remains open is a bound on `v`, the operator norm on one time slice of the part of the blocked action the fit does not explain. The note records what `v` would have to be and does not claim it is attainable.
- **Review:** written by an AI and checked by the same AI. No second reviewer, no human review, no external review.
- **The continuum mass gap is OPEN.**
