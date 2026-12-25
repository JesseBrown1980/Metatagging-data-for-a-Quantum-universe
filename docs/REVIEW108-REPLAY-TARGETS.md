# Review 108: replication targets and expected output (frozen before import)

Date: 2026-12-24.

**Status: Post-exploration replication, not a prospective prediction.**

This file and `review108/block108.hbp` are committed before the Review 108 program, test, workflow or note is in this repository. CI checks that order.

## Subject and class

**COMPUTATION OF THE LAST INPUT.** Review 107 left exactly one input — the size of one term on one plaquette. Being a one-plaquette quantity it can be **computed**, and this review computes it exactly through the character expansion, where every group integral becomes rational arithmetic. **No conclusion of Reviews 101 to 107 changes**, no status changes, and the checked homogeneous endpoint stays at **β ≤ 17/50**.

## Bytes to be imported

| File | SHA-256 |
|---|---|
| `review108/block108.py` | `cd0415eade53435d423ff25999f9973e85fb795fae1112ea93523181a795916a` |

## Frozen expected output

| Output | SHA-256 |
|---|---|
| `review108/block108.hbp` | `d96bb7ddff4c5baa140b2823800934dfb82fccd3fb2b67b745f786a95684ee42` |

## Targets

**P1 (Lemma X1).** The characters of SU(2) are orthonormal: the integral of `χ_a χ_b` is one exactly when `a = b`, certified by expanding in the Chebyshev basis of Review 107 and reading the trivial coefficient — **289 pairs**. This is what turns every group integral into rational arithmetic.

**P2 (Lemma X2).** Convolution multiplies the coefficients and divides by the dimension, so one decimation step takes `c_n` to `c_n²/(n+1)`. Classical, from Schur orthogonality; its **algebra** is certified here — associative, with the delta as unit, to spin 16.

**P3 (Theorem X3).** The departure of the blocked weight from the fitted single-plaquette model, with `ρ_n^block = ρ_n²/(n+1)`, the fit matching `ρ_1`, and `ε ≤ D/(1−M)` because `|χ_n| ≤ n+1`. Computed at fine couplings 1/20, 1/10, 1/5, 1/4, 1/3, 1/2: fitted coarse couplings `1248, 4983, 19738, 30617, 53597, 115642` millionths; departures at most `3, 14, 205, 504, 1635, 9131` millionths. Every ratio is a certified integer interval.

**P4 (Corollary X4).** Reviews 105 and 106 require `ε ≤ 3436565/16000000 ≈ 0.2148`. **The computed departure meets it at every coupling tested**, by a factor between 23 and 79,480. This is **asserted** in the program, not merely printed.

**N1 (negative controls).** Seven refusals inside the program: two different characters claimed non-orthogonal; convolution claimed to divide by nothing; the departure claimed small with the model left at the fine coupling; the truncation claimed exact; the requirement claimed met at a coupling where the series is out of control; separated intervals claimed to have no gap; a ratio's bounds claimed equal. The test adds eleven changes to the program, each of which must break it.

## Mutations that do not discriminate, recorded rather than counted

One candidate change was run and left out of the test because the program still passes with it: dropping the division by the dimension inside the squared ratio of Theorem X3. The requirement has so much headroom that the verdict does not change. The dimension division **is** exercised, by Lemma X2's unit test, which the corresponding mutation there does break.

## Scope

- **The blocking computed here is decimation along one direction**, where the blocked weight is an exact convolution and the character algebra closes. **The full four-dimensional blocking of the Wilson action is NOT computed here.**
- So this discharges the last input **in a model**, and shows the method reaches a number rather than an assumption. It does **not** discharge it for four-dimensional Yang–Mills.
- **Review:** written by an AI and checked by the same AI. No second reviewer, no human review, no external review.
- **The continuum mass gap is OPEN.**
