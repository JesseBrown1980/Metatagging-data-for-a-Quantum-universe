# Review 103: replication targets and expected output (frozen before import)

Date: 2026-12-24.

**Status: Post-exploration replication, not a prospective prediction.**

This file and `review103/sharp103.hbp` are committed before the Review 103 program, test, workflow or note is in this repository. CI checks that order.

## Subject and class

**SHARPENING AND A HYPOTHESIS DISCHARGED.** Lemma K: the sharp bound on `S₂` is the lower root of `u S₂² − 2 S₂ + u ≥ 0`, not `u` itself, which recovers the factor of two Review 102 lost. Theorem L: **if the fine weight is reflection positive and the blocking kernel is a product over sites, the blocked weight is reflection positive** — which discharges the positivity hypothesis carried by Reviews 101 and 102. The other hypothesis, that the blocked weight has a transfer operator at all, still stands. No status changes, and the checked homogeneous endpoint stays at **β ≤ 17/50**.

## Bytes to be imported

| File | SHA-256 |
|---|---|
| `review103/sharp103.py` | `2f8016147ec0c095a5eb89d137881419902c508e6844d0501063713eb4adeab2` |

## Frozen expected output

| Output | SHA-256 |
|---|---|
| `review103/sharp103.hbp` | `76c1bee90149931e971090e1954dcbf7e8a570984fc9748c775b52523bf57921` |

## Targets

**P1 (Lemma K).** 224 certified instances; the sharp bound is strictly below the bound of Review 102 in **217 of 224**. In the remaining seven the rational grid does not separate them. No square root is ever taken.

**P2 (Theorem L).** 96 instances over three block lengths, four fine couplings, four kernels and two ring lengths: the fine weight is reflection positive in every one, and **the blocked weight is reflection positive in every one; broken = 0**.

**T1 (the transfer form).** The blocked weight is computed as `Tr(∏_j D(V_j) Mᵇ)`. This was checked against brute-force enumeration over the fine ring before being used.

**T2 (the tool).** The positive-semidefinite decomposition of Review 98 certifies both the half-space Gram matrix and the order of quadratic forms. No division, no solver, no eigenvalues.

**N1 (negative controls).** Six refusals: a ring too short to reflect; an operator whose fourth trace vanishes; a distance outside the range; the claim that a fine Ising ring is not reflection positive; **a weight that is genuinely not reflection positive, so that the Gram check is shown to be able to fail**; and the claim that the sharp bound is not sharper.

## Scope

- Theorem L assumes the fine weight is reflection positive. For the Wilson action about a plane of sites that is classical and is not reproved here.
- Lemma K is a seventeen per cent gain in the per-plaquette requirement, not a large one. The large factor still missing is the triangle inequality over the slice, which a cluster expansion would replace.
- **Review:** written by an AI and checked by the same AI. No second reviewer, no human review, no external review.
- **The continuum mass gap is OPEN.**
