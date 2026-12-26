# Review 120: replication targets and expected output (frozen before import)

This file and `review120/volume120.hbp` are committed before the Review 120 program, test, workflow or note is in this repository. CI checks that order.

## Classification, fixed before import

| Class | Atlas node | Rule |
|---|---|---|
| **CORRECTION OF A HEADLINE**. Review 105's requirement still carries the volume; the per-excitation allowance falls as the inverse square root of it, and the budget empties at N = 3780 | `YM4-VOLUME-R120` | Status DRAFT_CHECKED. Its scope must say that **Theorems R and S of Review 105 and the arithmetic of its budget are untouched**, that **what is withdrawn is a statement about the budget and not the budget**, and that **the gain over the triangle inequality is the square root of the volume, not the removal of it**. **No status promotion**; `YM4-LANDING-R94` and `YM4-BRIDGE-R89` stay CONDITIONAL and the checked homogeneous endpoint stays at **beta <= 17/50** |

**How these were found.** By an adversarial agent review of Reviews 75 to 111 on 25 December, not by the author. This review takes up the last of the six serious items that review raised against Reviews 105, 106 and 107.

**Review level.** Written by an AI, checked by the same AI, prompted by a different AI reading the work cold. No human review and no external review are recorded.

**Classification, fixed before import.** This is a correction. It does not advance the open question.

## Bytes to be imported

| File | SHA-256 |
|---|---|
| `review120/volume120.py` | `cbb5e9e6555162d2908d908316fbeb0e2f4b4eaa3e24e959a6f19ba4c5bebdc5` |

## Expected output

| Output | SHA-256 |
|---|---|
| `review120/volume120.hbp` | `5ebeee282fa0d7d33a4b6f622ac78b0a86b27ebd20164d8138f01b4f5ccb1317` |

`-O` is byte-identical. No division operator and no rational-number library.

## The claim being corrected

The headline of Review 105, repeated in P3 and P4 of its targets file, is that after Theorem S **"the requirement no longer carries `N` at all"**. The requirement it means is

```
C  sum_{m=1}^{L}  (N^m / m!) (alpha beta)^{T m}   <=   x
```

at that review's own frozen constants `C = 1`, `L = 4`, `T = 2`, `beta = 1/439`, `x = 19803/10^6`. `N` appears in it explicitly. What the headline can only mean is that the largest admissible `alpha` does not depend on `N`. It does.

## What is certified

### D1 — alpha_max squared times N is constant

Found by exact integer bisection on the same `10^-6` grid the review uses, at the review's own constants:

| N | alpha_max | alpha_max^2 x N |
|---|---|---|
| 48 | 8.873130 | 3779.15 |
| 192 | **4.436565** | 3779.15 |
| 768 | 2.218282 | 3779.15 |
| 3072 | 1.109141 | 3779.15 |

`alpha_max` **halves each time `N` quadruples**. The 4.436565 at `N = 192` is the value in Review 105's own frozen receipt, reproduced here by an independent bisection. The spread of the product across the four volumes is **1703 per 10^6**, which is exactly **two steps of the alpha grid** — the product is constant to the resolution of the grid the review itself chose.

The reason is in the budget: the `m = 1` term alone carries **990227 per 10^6** of the level sum, and that term is `N (alpha beta)^T`. So what the budget fixes is `alpha^T N`, and at the frozen `T = 2` that is `alpha^2 N`.

### D2 — the budget empties at N = 3780

| quantity | value |
|---|---|
| largest volume with an admissible `alpha >= 1` | **3779** |
| budget empty from | **3780** |
| Review 107's slice | 192 |
| margin in volume | 19 |
| smallest slice side with an empty budget | **11** (N = 3993) |

`alpha >= 1` is what the hypothesis means: `alpha < 1` would say the perturbed ratios are smaller than the unperturbed ones at every level. The review's own case sits about a factor of twenty inside the wall. A slice of side 11 or more does not.

### D3 — the law, and the agreement with Review 118

The volumes span a factor of **64** and `alpha_max` falls by a factor of **8**, which is its square root. The law is

```
alpha   proportional to   N^{-1/2}
```

and more generally the per-excitation allowance falls as `N^{-1/T}`.

This is the same exponent **Review 118 reaches from the other side**: the vacuum-to-level-4 block of a sum of `N` one-plaquette departures has one entry per plaquette with orthogonal images, so its norm is `sqrt(N) eps beta^2` and the constant of (A2) carries the volume as `sqrt(N)`. Two independent routes, the same power of the volume.

The gain of Reviews 105 to 107 over the triangle inequality is **real** — `sqrt(N)` in place of `N` — and it is not the removal of `N`.

### D4 — the withdrawal

> "The requirement no longer carries `N` at all"

is withdrawn and replaced by

> the requirement carries `N` as `alpha^T N`, so the per-excitation allowance falls as `N^{-1/T}`, and at the frozen `T = 2` as the inverse square root of the volume.

**Theorems R and S of Review 105 are untouched**, and so is the arithmetic of the budget. The audit found both written proofs valid. What is withdrawn is a statement *about* the budget.

## Negative controls

Eight, all rejected.

| Control | What it claims |
|---|---|
| `ALPHA_INDEPENDENT_OF_THE_VOLUME` | the withdrawn claim itself |
| `PRODUCT_NOT_CONSTANT` | alpha^2 N drifts beyond one grid step |
| `FIRST_POWER_INSTEAD_OF_THE_SQUARE` | alpha N is the invariant |
| `BUDGET_SURVIVES_PAST_THE_WALL` | an admissible alpha at N = 3780 |
| `WALL_ALREADY_AT_THE_SLICE` | the review's own slice is past the wall |
| `RECEIPT_ALPHA_NOT_REPRODUCED` | a different alpha at the review's own N |
| `LEADING_TERM_IS_NEGLIGIBLE` | the m = 1 term is a small part of the sum |
| `BISECTION_OFF_BY_ONE` | one grid step above the largest alpha fits |

Six source mutations are replayed by the test, all caught.

**One mutation is recorded as non-discriminating.** Replacing `lo = mid` by `lo = mid - 1` in the bisection leaves the answer unchanged, because the loop ends at `hi - lo = 1` with `hi` the first inadmissible value, so `lo` is still the largest admissible one. It is kept out of the test rather than counted as a pass. The content it was meant to probe is covered by `BISECTION_OFF_BY_ONE`, which is rejected.

## What is not claimed

Nothing here touches Theorem R, Theorem S, or the budget's arithmetic. Nothing here touches the spectral gap. The wall at `N = 3780` is a property of the frozen constants `T = 2`, `beta = 1/439`, `x = 19803/10^6`; it is not a statement about Yang-Mills.
