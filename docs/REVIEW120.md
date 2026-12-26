# Review 120 — The volume Review 105 said it had removed

**Date.** 26 December 2026. **Class.** Correction of a headline. **Status.** DRAFT_CHECKED.
**Review level.** Written by an AI and checked by the same AI, prompted by a different AI reading the work
cold. No human review and no external review are recorded.

## Why this exists

The headline of Review 105, repeated in P3 and P4 of its targets file, is that after Theorem S **"the
requirement no longer carries `N` at all"**. The requirement is

```
C sum_{m=1}^{L} (N^m / m!) (alpha beta)^{T m}  <=  x
```

at that review's own frozen `C = 1`, `L = 4`, `T = 2`, `beta = 1/439`, `x = 19803/10^6`. `N` is in it
explicitly. What the headline can only mean is that the largest admissible `alpha` does not depend on `N`.

## What it finds

**`alpha_max^2 N` is constant.** By exact integer bisection on the review's own `10^-6` grid: as `N` runs
48, 192, 768, 3072 the largest admissible `alpha` runs 8.873130, 4.436565, 2.218282, 1.109141 — halving
each time `N` quadruples — and the product stays at **3779.15**, with a spread of exactly two steps of the
alpha grid. The 4.436565 at `N = 192` is the value in Review 105's own frozen receipt, reproduced
independently here.

The reason is in the budget: the `m = 1` term alone carries **99.02 %** of the level sum, and that term is
`N (alpha beta)^T`. What the budget fixes is `alpha^T N`.

**The budget is empty at `N = 3780`.** Beyond that there is no admissible `alpha >= 1` at all. Review
107's slice carries `N = 192`, a factor of about twenty inside the wall; **a slice of side 11 or more is
outside it**.

**The honest law is `alpha ∝ N^{-1/2}`.** That is the same exponent **Review 118** reaches from the other
side, through the norm of the vacuum-to-level-4 block. Two independent routes, the same power of the
volume. The gain of Reviews 105 to 107 over the triangle inequality is **real** — `sqrt(N)` in place of
`N` — and it is not the removal of `N`.

## What is withdrawn

> "The requirement no longer carries `N` at all"

replaced by: the requirement carries `N` as `alpha^T N`, so the per-excitation allowance falls as
`N^{-1/T}`, and at the frozen `T = 2` as the inverse square root of the volume.

**Theorems R and S are untouched**, and so is the arithmetic of the budget — the audit found both written
proofs valid. What is withdrawn is a statement *about* the budget.

## Replication

`review120/volume120.py`, expected output `review120/volume120.hbp`, targets frozen in
[`REVIEW120-REPLAY-TARGETS.md`](REVIEW120-REPLAY-TARGETS.md) before the program was imported. Integers
only. Eight negative controls, all rejected; six source mutations replayed by the test, all caught, and
one mutation recorded as non-discriminating rather than counted as a pass.
