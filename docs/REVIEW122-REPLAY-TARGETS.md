# Review 122: replication targets and expected output (frozen before import)

This file and `review122/tail122.hbp` are committed before the Review 122 program, test, workflow or note is in this repository. CI checks that order.

## Classification, fixed before import

| Class | Atlas node | Rule |
|---|---|---|
| **CORRECTION PLUS A CLOSED OPEN ITEM**. Review 118's allowance figure is withdrawn for a larger one, and the question Review 118 raised and declined to answer is answered | `YM4-TAIL-R122` | Status DRAFT_CHECKED. Its scope must say that **Review 118's finding that the bands overlap from level six stands as a fact**, that **what is withdrawn is only the suggestion that Theorem S is thereby in trouble**, and that **the continuum limit, hypothesis (H) and the box-number route are untouched**. **No status promotion**; `YM4-LANDING-R94` and `YM4-BRIDGE-R89` stay CONDITIONAL and the checked homogeneous endpoint stays at **beta <= 17/50** |

**How these were found.** By the author, re-checking Review 118's own figures and re-examining the open item it left, after Reviews 118 to 121 were merged.

**Review level.** Written by an AI and checked by the same AI. No human review and no external review are recorded.

**Classification, fixed before import.** A correction and the closure of an open item inside the level decomposition. It does not advance the open question.

## Bytes to be imported

| File | SHA-256 |
|---|---|
| `review122/tail122.py` | `31b028e529401a5b913051229596b3bf11d16febb62946afd1b306347e59433e` |

## Expected output

| Output | SHA-256 |
|---|---|
| `review122/tail122.hbp` | `04050ac8eb2dd90c4142464348c0f92e55a649f23aa5e78dbd32d64d1403cd20` |

`-O` is byte-identical. No division operator and no rational-number library.

## F1 — the allowance figure 19 is withdrawn for 52

Review 118 published **"the honest gain at the levels Review 106 runs is 19"**. It is not. Review 106 sets `LEVELS = 3` and loops over `range(LEVELS+1)`, so it runs levels 0, 1, 2 and 3: its **highest level is three** and the band width it needs is `3! = 6`, not `4! = 24`.

| sigma | m | allowance (x 10^6) | gain over 64/100 | pairing |
|---|---|---|---|---|
| 2 | 3 | 49326278 | 77 | Review 106 and Review 116, `SIGMA = 2` |
| **6** | **3** | **33671931** | **52** | **honest, at Review 106's own levels** |
| 24 | 4 | 12520427 | 19 | a **four-level** run Review 106 never performs |

The `m` is the one Review 116 used, `LEVELS = 3`; only the band width changes. The chain is **340, then 77, then 52**. Review 118 over-corrected.

## F2 — a graded head and one tail block

Review 118 showed the level-`m` and level-`(m+1)` bands overlap from `m = 6`, and concluded the decomposition is unavailable above level five **with no replacement supplied**. The replacement is this: the levels above the head **do not need to be separated from each other, only from the head**.

Everything follows from one inequality on the coefficients, certified here for **every pair with `a + b <= 192`**, the plaquette count of the slice — **9216 pairs, no violations**:

```
c_(a+b) c_0  <=  c_a c_b
```

- With `b = 1` and induction: `c_n c_0^(n-1) <= c_1^n`, so **every configuration at level `m` has eigenvalue at most `beta^m`** — the spread partition is the maximum, for all levels up to 192, with no partition enumeration.
- Merging two parts lowers the product, so the single-part partition is the minimum and the **bottom of level `L` is `c_L/c_0`**.

Hence the whole tail lies in `(0, beta^(L+1)]`, and it is one block strictly below level `L` exactly when

```
beta^(L+1) < c_L/c_0     equivalently     L! beta < 1
```

The exact test and the shorthand agree at every level. At `beta = 1/439` the largest such `L` is **5**.

> **Levels 0 to 5 are graded individually, and every level from 6 up lies strictly below level 5.**

At Review 106's own highest level, three, the head's bottom sits a factor of **73** above the tail's top.

## F3 — Theorem S does not need the grading above level five

Review 105's budget is `C sum_m (N^m/m!)(alpha beta)^{Tm}`, which is `sum_m (nx)^m/m!` with `nx = N (alpha beta)^T`. The tail beyond any level is bounded by **Review 117's majorant, which uses no property of the level decomposition at all**.

| L | levels 1..L (x 10^6) | tail bound, parts per 10^18 of the budget | budget holds with the tail |
|---|---|---|---|
| 3 | 19802 | 312340225422 | yes |
| 4 | 19802 | 1224162017 | yes |
| 5 | 19802 | **3998988** | yes |

The tail beyond the graded head is **four parts in ten thousand billion** of the budget.

A further fact falls out. By Review 120, `alpha_max^2 N` is constant; and at the frozen `T = 2`, `nx = alpha^2 N beta^2`. So **`nx` does not depend on `N`** — certified here at `N = 48` and `N = 192` to within one part in 10^6 — and the tail bound is **volume-independent**.

**Review 118's open item is closed.**

## F4 — what remains

Review 118's finding **stands as a fact**: the bands do overlap from level six, and the model is not graded level by level above five. What is withdrawn is only the suggestion that Theorem S is thereby in trouble. The continuum limit, hypothesis (H) and the box-number route are untouched, and no status is promoted.

## Negative controls

Eight, all rejected.

| Control | What it claims |
|---|---|
| `REVIEW_118_FIGURE_WAS_RIGHT` | 19 is the gain at Review 106's levels |
| `BAND_WIDTH_FROM_A_LEVEL_NOT_RUN` | Review 106 runs four levels |
| `SUPERADDITIVITY_REVERSED` | merging two parts raises the product |
| `TAIL_SEPARATES_EVERYWHERE` | the tail block sits below every level |
| `HEAD_REACHES_LEVEL_SIX` | the graded head runs to level six |
| `TAIL_NEEDS_THE_GRADING` | the majorant fails its ratio test at the head |
| `NX_MOVES_WITH_THE_VOLUME` | `nx` depends on `N` |
| `BUDGET_FAILS_WITH_THE_TAIL` | the tail breaks the budget |

Eight source mutations are replayed by the test, all caught. Each falsifies a claim rather than removing a check that passes.

## What is not claimed

The coefficient inequality is **certified for pairs up to `a + b = 192`, not proved for all `a` and `b`**. The coefficients are the truncated ones the project uses, here at order 200 rather than Review 107's 40, so that levels up to 192 are represented at all. Nothing here touches the spectral gap, the continuum, or hypothesis (H).
