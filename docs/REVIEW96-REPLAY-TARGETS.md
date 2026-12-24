# Review 96: replication targets and expected output (frozen before import)

Date: 2026-12-24.

**Status: Post-exploration replication, not a prospective prediction.**

This file and `review96/matrix96.hbp` are committed before the Review 96 program, test, workflow or note is in this repository. CI checks that order.

## Subject and class

**MATRIX LAWS.** The steps about matrices and operators that sit around the polynomial cores certified in Review 95: Bessel's inequality, Cauchy-Schwarz for traces, power sums, and the convexity step of Theorem B of Review 89. Three of the six are **checked on instances only, not proved**. No status changes, and the checked homogeneous endpoint stays at **β ≤ 17/50**.

Method and the integer-only rule follow [The matrix law essentials](https://github.com/JesseBrown1980/The-matrix-law-essentials): integer certificates, Sylvester's criterion with fraction-free determinants, no floating point, no division, no solver.

## Bytes to be imported

| File | SHA-256 |
|---|---|
| `review96/matrix96.py` | `803ccbf5877bcee407be46f24f6d13b6b4e690c7533ddabf86d5221a284e90cb` |

## Frozen expected output

| Output | SHA-256 |
|---|---|
| `review96/matrix96.hbp` | `f69ebfb8f557c972e827aa10b84b41283de34d16ca85a03ee95aed837a1ff685` |

## Targets

**P1 (M1, Gram).** Every Gram matrix is positive semidefinite: 240 instances, certified per instance by Sylvester with integer determinants; smallest determinant 285.

**P2 (M1b, Bessel).** The sum of squared projections against an orthogonal integer family, denominators cleared: 180 instances, 1 equality.

**P3 (M2, trace Cauchy-Schwarz).** Tr(XY)² ≤ Tr(X²)Tr(Y²): 240 instances, certified as a 2×2 Gram determinant.

**P4 (M3, power sums).** Tr(T^{sq}) ≤ (Tr T^s)^q for T positive semidefinite: 1440 instances, **checked only**.

**P5 (M4, Hölder).** (Σx^{2q})(Σx)^{2q−2} ≥ (Σx²)^{2q−1}: 714 instances, **checked only**.

**P6 (M5, trace convexity).** Tr(C T^p C T^p) ≤ Tr(C T^g C T^{2p−g}): 1350 instances, **checked only**; its core, (u−v)² ≥ 0, certified over the integers in 500 instances.

**N1 (negative controls).** Six changes rejected: an indefinite matrix, a semidefinite matrix that is not definite, a perturbed Gram, the power-sum inequality reversed, and the arithmetic-geometric mean step reversed; the identity Gram is accepted.

## Scope

- **Instances are not a proof of a general law.** M3, M4 and M5 are checked, not proved; their proofs are in the notes of Reviews 82 and 89 and are read by one AI.
- Theorem B of Review 89 as a whole, the estimates of Reviews 85, 88, 90, 91 and 93, and Theorem D of Review 94 are not covered.
- **Review:** written by an AI and checked by the same AI. No second reviewer, no human review, no external review.
- **The continuum mass gap is OPEN.**
