# Review 124: replication targets and expected output (frozen before import)

This file and `review124/window124.hbp` are committed before the Review 124 program, test, workflow or note is in this repository. CI checks that order.

## Classification, fixed before import

| Class | Atlas node | Rule |
|---|---|---|
| **NEGATIVE RESULT ABOUT A ROUTE'S RANGE, AND A WITHDRAWAL**. The per-excitation route's coupling window narrows as the slice grows and never reaches the couplings at which the project's own results live; Review 123's suggestion that the blocking chain might supply the weakening is withdrawn | `YM4-WINDOW-R124` | Status DRAFT_CHECKED. Its scope must say that **Reviews 105, 106 and 107 are not shown to be wrong and their theorems stand**, that **what is established is the range in which they are available**, that **asymptotic freedom is a stated physical input and H4 does not rest on it**, and that **the box-number route is untouched and nothing certified is lost**. **No status promotion**; `YM4-LANDING-R94` and `YM4-BRIDGE-R89` stay CONDITIONAL and the checked homogeneous endpoint stays at **beta <= 17/50** |

**How this was found.** By checking the conventions behind Review 123's own suggestion before acting on it, and discovering the suggestion was backwards.

**Review level.** Written by an AI and checked by the same AI. No human review and no external review are recorded.

**Classification, fixed before import.** A negative result about reach, plus the withdrawal of a suggestion this author made one review earlier. It does not advance the open question; it removes a false lead.

## Bytes to be imported

| File | SHA-256 |
|---|---|
| `review124/window124.py` | `9b0fa568a48b3c85ae7ec6b5673c5b9715141609f34b7052ca38d04b400c6fe3` |

## Expected output

| Output | SHA-256 |
|---|---|
| `review124/window124.hbp` | `d82563afb74a3fdce246fdea6f5f6de1dc996a43c355b61973195a4af731a999` |

`-O` is byte-identical. No division operator and no rational-number library.

## H1 — the budget target does not depend on the coupling

Review 105's `x` is the largest value with `(1+x)^2 <= 1 + 1/25`, which is **19803/10^6**. It depends on the threshold **alone** — not on beta, not on the volume, not on the separation, not on the model. That is what makes it legitimate to hold `x` fixed while varying beta, as Review 123 did, and it is certified here from the threshold.

## H2 — the window narrows as the slice grows

For each slice the widest character-expansion parameter `b` the budget admits is found by bisection, with **beta = c_1/c_0 recomputed from the expansion at every step** rather than approximated by `b`.

| side | N | widest b (x 10^6) | widest Wilson beta (x 10^4) |
|---|---|---|---|
| **2** | 24 | **28588** | **571** |
| 3 | 81 | 15559 | 311 |
| 4 | 192 | 10106 | 202 |
| 6 | 648 | 5501 | 110 |
| 8 | 1536 | 3573 | 71 |
| 10 | 3000 | 2556 | 51 |

The window is **widest at the smallest slice** and shrinks from there.

It is also **the same at every truncation order** checked — 12, 20, 40 and 60 all give `b = 10106/10^6` at side 4 — so the window is a property of the model, not of where the expansion is cut.

## H3 — the project's own couplings lie outside the window at every slice size

| Wilson beta | what it is | admissible on any slice | beyond the widest window | beyond Review 107's slice |
|---|---|---|---|---|
| 17/50 | checked homogeneous endpoint | **no** | 5.946x | 16.821x |
| 33/50 | proof-candidate top | **no** | 11.543x | 32.653x |
| 2/439 | Review 107's own | yes | — | — |

The window is **real but narrow**, and it lies **strictly inside** the box-number route's registered range of Wilson beta up to 33/50. **Nothing certified is lost.**

## H4 — the two sides move apart, with no physics input needed

Review 123 certified that the coupling the route **requires** grows as `s^(3/2)`. This review certifies that the coupling it **admits** shrinks as the slice grows — from `571/10^4` at side 2 to `51/10^4` at side 10. Both come from the same budget, so the gap between what is needed and what is available **widens in both directions at once**.

## H5 — the continuum direction makes it worse, and that part is not certified

In the box-number setting `s` is a **lattice size at a box of fixed physical size**, so large `s` means small lattice spacing; by asymptotic freedom small spacing means **large** Wilson beta, which is further from the window, not closer.

**Asymptotic freedom is a stated physical input, not certified in this repository, and H4 does not rest on it.**

> Review 123's suggestion that the blocking chain might supply the weakening is **withdrawn**: the window narrows rather than widens, and the continuum direction is opposite.

## Negative controls

Nine, all rejected.

| Control | What it claims |
|---|---|
| `TARGET_DEPENDS_ON_BETA` | a larger target also satisfies the defining inequality |
| `WINDOW_WIDENS_WITH_THE_SLICE` | the window grows with the slice |
| `CHECKED_ENDPOINT_IS_ADMISSIBLE` | the checked endpoint fits on the smallest slice |
| `CANDIDATE_TOP_IS_ADMISSIBLE` | the proof-candidate top fits anywhere |
| `BETA_EQUALS_B` | beta may be read off as `b` itself |
| `REVIEW_107_COUPLING_INADMISSIBLE` | Review 107's own coupling fails on its own slice |
| `WINDOW_EMPTY_EVERYWHERE` | no coupling at all is admissible |
| `BISECTION_OFF_BY_ONE` | one grid step past the widest coupling still fits |
| `WINDOW_MOVES_WITH_THE_TRUNCATION` | the window depends on where the expansion is cut |

Seven source mutations are replayed by the test, all caught.

**Mutating the truncation order is recorded as non-discriminating rather than counted as a pass.** At these couplings the expansion has converged long before any cut in the sweep, which is itself certified in H2 — so no truncation mutation can bite, and the program says so in the control's own docstring.

## What is not claimed

Reviews 105, 106 and 107 are **not shown to be wrong**: their theorems stand and this review changes none of them. What is established is the **range in which they are available**. The box-number route is untouched. This says nothing about whether the mass gap is within reach; it says one of the two routes cannot be used to extend the other.
