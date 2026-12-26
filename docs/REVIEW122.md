# Review 122 — The allowance corrected, and Review 118's open item closed

**Date.** 26 December 2026. **Class.** Correction plus a closed open item. **Status.** DRAFT_CHECKED.
**Review level.** Written by an AI and checked by the same AI. No human review and no external review are
recorded.

## F1 — 19 was wrong; it is 52

Review 118 corrected Review 106's factor of 340 and Review 116's correction of it to 77, and published
**"the honest gain at the levels Review 106 runs is 19"**. Review 106 sets `LEVELS = 3` and loops over
`range(LEVELS+1)`: it runs levels 0 to 3, so its highest level is **three** and the band width it needs is
`3! = 6`, not `4! = 24`. With the same `m = 3` Review 116 used, the allowance gives **52**. The 19 came
from a **four-level** run Review 106 never performs. The chain is **340, then 77, then 52** — Review 118
over-corrected.

## F2 — the grading is not lost above level five; it becomes a head and a tail block

Review 118 showed the bands overlap from level six and said no replacement was supplied. Here is the
replacement: the levels above the head **need not be separated from each other, only from the head**.

One inequality does all the work, certified for every pair with `a + b <= 192` — 9216 pairs, no
violations:

```
c_(a+b) c_0  <=  c_a c_b
```

With `b = 1` and induction it gives `c_n/c_0 <= beta^n`, so every level-`m` configuration has eigenvalue
at most `beta^m` **for all levels up to 192, with no partition enumeration**; merging parts gives the
single-part partition as the minimum. So the tail lies in `(0, beta^(L+1)]` and sits strictly below level
`L` exactly when `L! beta < 1` — at `beta = 1/439`, up to **L = 5**.

> **Levels 0 to 5 graded individually; every level from 6 up strictly below level 5.**

At Review 106's own highest level the head's bottom sits a factor of **73** above the tail's top.

## F3 — Theorem S does not need the grading above level five

The budget is `sum_m (nx)^m/m!` with `nx = N (alpha beta)^T`, and **Review 117's majorant bounds the tail
using no property of the level decomposition at all**. Beyond the graded head the tail is **four parts in
ten thousand billion** of the budget, and the budget closes with the tail included at every level checked.

By Review 120 `alpha_max^2 N` is constant, and `nx = alpha^2 N beta^2` at the frozen `T = 2`, so **`nx`
does not depend on `N`** and the tail bound is volume-independent.

**Review 118's open item is closed.**

## What this does not say

Review 118's finding **stands as a fact**: the bands overlap from level six and the model is not graded
level by level above five. Only the suggestion that Theorem S is thereby in trouble is withdrawn. The
coefficient inequality is certified for pairs up to `a + b = 192`, **not proved for all pairs**. The
continuum limit, hypothesis (H) and the box-number route are untouched.

## Replication

`review122/tail122.py`, expected output `review122/tail122.hbp`, targets frozen in
[`REVIEW122-REPLAY-TARGETS.md`](REVIEW122-REPLAY-TARGETS.md) before the program was imported. Integers
only. Eight negative controls, all rejected; eight source mutations replayed by the test, all caught.
