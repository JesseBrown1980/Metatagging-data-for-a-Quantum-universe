# Review 104: replication targets and expected output (frozen before import)

Date: 2026-12-24.

**Status: Post-exploration replication, not a prospective prediction.**

This file and `review104/weaker104.hbp` are committed before the Review 104 program, test, workflow or note is in this repository. CI checks that order.

## Subject and class

**CORRECTION AND WEAKENING.** Corollary H2 of Review 101 claimed that a bound on the operator norm of `log A − log B` delivers the order of quadratic forms. **That is false** — the exponential is not operator monotone — and it is **withdrawn**. What H2 delivers, by Weyl's inequality on the logarithms, is the two-sided eigenvalue comparison `(1−d) λ_i(B) ≤ λ_i(A) ≤ (1+d) λ_i(B)`, which is the only thing Theorems H, J and K ever use. The hypothesis becomes **strictly weaker**, so the theorems apply more widely and **no conclusion changes**. No status changes, and the checked homogeneous endpoint stays at **β ≤ 17/50**.

## Bytes to be imported

| File | SHA-256 |
|---|---|
| `review104/weaker104.py` | `16b99c5f5080253f17c9f962c5006a7cbcb9621ffb09206d50df4e22d503b597` |

## Frozen expected output

| Output | SHA-256 |
|---|---|
| `review104/weaker104.hbp` | `ee28a63fc8f9375fa9af7866200dc916e422123ee5008b5e52133b1653a72a33` |

## Targets

**P1 (Lemma N1).** Four integer pairs with identical characteristic polynomials — so the eigenvalue comparison holds with `r = 1` — for which **neither** difference is positive semidefinite. Both facts certified over the integers.

**P2 (Lemma N).** Theorems H and J hold under the two-sided eigenvalue comparison alone: 1185 instances with **genuinely different spectra**, no violation. In **869 of the 1185 the order of quadratic forms fails**, so those cases were outside the reach of the hypothesis as Review 101 stated it.

**P3 (the correction).** Corollary H2 of Review 101 is corrected: a bound on the logarithms gives the eigenvalue comparison by Weyl, not the order of quadratic forms. The conclusions of Reviews 101, 102 and 103 are unchanged.

**P4 (Lemma N2).** The hypothesis and the box number are both unchanged by a positive multiple, so the quantity to bound is the **spread** of `log A − log B`, not its norm.

**N1 (negative controls).** Six refusals: a distance outside the range; an operator whose fourth trace vanishes; the claim that two matrices with the same characteristic polynomial have different spectra; the claim that the order of quadratic forms holds for a separating pair; a box number asserted below zero; and the eigenvalue comparison asserted with the two sides exchanged. The test adds seven changes to the program, one of which **drops the lower side of the comparison and shows Theorem H then fails** — the two-sidedness is therefore certified, not assumed.

## Scope

- Lemma N is an observation about what the earlier proofs use. It adds no new estimate, and no number in Reviews 101 to 103 moves.
- The instances use diagonal matrices with different spectra, then permuted, so that eigenvalues are exact integers and the two hypotheses can be separated exactly. An earlier draft permuted the *same* spectrum, which made every bound an equality and tested nothing.
- **Review:** written by an AI and checked by the same AI. No second reviewer, no human review, no external review.
- **The continuum mass gap is OPEN.**
