# Review 98: replication targets and expected output (frozen before import)

Date: 2026-12-24.

**Status: Post-exploration replication, not a prospective prediction.**

This file and `review98/laws98.hbp` are committed before the Review 98 program, test, workflow or note is in this repository. CI checks that order.

## Subject and class

**LAWS CLOSED.** The three matrix and scalar laws that Review 96 recorded as *checked on instances only, and not proved* — the power-sum law M3, the Hölder step M4 and the trace convexity step M5 — are closed here. No status changes, and the checked homogeneous endpoint stays at **β ≤ 17/50**.

* **M5 is proved outright**, by the identity `Σ X² = 2 Tr(C T^{2m} C T^{2p−2m}) − 2 Tr(C T^p C T^p)` with `X = T^m C T^{p−m} − T^{p−m} C T^m`. The identity needs only symmetry and the cyclic property of the trace, so the positive semidefiniteness of `T` that Review 96 assumed is **not needed**. Because `X` has to be a polynomial in `T`, **an odd first exponent is not covered**.
* **M3 and M4 are proved in the note** and carried by per-instance integer certificates: for M3 an exact integer decomposition `N P = Σ c_k u_k u_kᵀ` that signs the trace of a product of two positive semidefinite matrices without a square root; for M4 a positive-coefficient tangent-line identity and its weighted sum.

## Bytes to be imported

| File | SHA-256 |
|---|---|
| `review98/laws98.py` | `a90079435865c75b7d3812ca9fd339270378216abe659b5c7ab63687e8c13d06` |

## Frozen expected output

| Output | SHA-256 |
|---|---|
| `review98/laws98.hbp` | `43c42fc6edbe7524565e49726c2030a50fe4cc8c46a91e519419dbdd244d360d` |

## Targets

**L1 (M5, trace convexity).** The sum-of-squares identity holds and the law follows: 1000 instances over sizes 2 to 6, exponents `p` from 1 to 5 and every `m` from 0 to `p`, no violation. Evidence `PROVED`; first exponent even only; positive semidefiniteness of `T` not needed.

**L2 (M3, power sums).** `Tr(A^q) ≤ (Tr A)^q` for positive semidefinite `A`: 200 instances, 600 chain steps, each step signed by the integer decomposition, no violation. Evidence `CERTIFIED_PER_INSTANCE`.

**L3 (M4, Hölder).** `(Σ x^{r+1})(Σ x)^{r−1} ≥ (Σ x²)^r` for `x ≥ 0` and `r = 3, 5, 7, 9, 11`: the tangent-line quotient has smallest coefficient 1 at every exponent, and the weighted identity holds in 400 instances over widths 1 to 8, no violation. Evidence `CERTIFIED`.

**T1 (the tool).** `N P = Σ c_k u_k u_kᵀ` with `N` and every `c_k` a positive integer and every `u_k` an integer vector: symmetric elimination with the pivot kept as a factor instead of divided out. No division, no solver, no square root.

**N1 (negative controls).** Seven refusals inside the program: an indefinite matrix offered to the chain; a second matrix that is not positive semidefinite; a negative weight in the Hölder step; the tangent identity at an exponent below two; an exponent outside the range of the convexity identity; the decomposition asked to reproduce the trace of the wrong product; and a matrix with a zero pivot on a row that is not zero. The test adds nine mutations of the source, each of which must stop the program with a named failure.

A tenth mutation was tried and left out: relaxing the guard against a negative weight in the Hölder step does **not** change the outcome, because a second check inside the same function catches the negative term. It is recorded here rather than counted.

## Scope

- **An odd first exponent is not covered** by L1. For odd `g` the law follows from the even case applied to a positive semidefinite square root, which is not a polynomial and is not certified here.
- Theorem B of Review 89 as a whole, the specific estimates of Reviews 85, 88, 90, 91 and 93, Theorem D of Review 94 for the real blocking, and the measurement of Review 97 are not covered.
- **Review:** written by an AI and checked by the same AI. No second reviewer, no human review, no external review.
- **The continuum mass gap is OPEN.**
