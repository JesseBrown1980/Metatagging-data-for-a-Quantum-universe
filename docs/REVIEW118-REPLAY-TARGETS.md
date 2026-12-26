# Review 118: replication targets and expected output (frozen before import)

This file and `review118/band118.hbp` are committed before the Review 118 program, test, workflow or note is in this repository. CI checks that order.

## Classification, fixed before import

| Class | Atlas node | Rule |
|---|---|---|
| **CORRECTION WITH A STRUCTURAL LIMIT**. The band of Review 107 is a factorial, not a constant; the grading it supports exists on a bounded range of levels and not on the slice | `YM4-BAND-R118` | Status DRAFT_CHECKED. Its scope must say that **the gain of Reviews 105 to 107 is real but is the square root of the volume, not the removal of the volume**, that **the level grading is unavailable above level five at the coupling those reviews use**, and that **no replacement for the level sum above that point is supplied here**. **No status promotion**; `YM4-LANDING-R94` and `YM4-BRIDGE-R89` stay CONDITIONAL and the checked homogeneous endpoint stays at **beta <= 17/50** |

**How these were found.** By an adversarial agent review of Reviews 75 to 111 on 25 December, not by the author. This review takes up two of the six serious items that review raised against Reviews 105, 106 and 107.

**Review level.** Written by an AI, checked by the same AI, prompted by a different AI reading the work cold. No human review and no external review are recorded.

**Classification, fixed before import.** This is a correction and a negative structural result. It does not advance the open question.

## Bytes to be imported

| File | SHA-256 |
|---|---|
| `review118/band118.py` | `c09308d9ddf8a76ebf036b6a8a9b158b788eaf72011ee48db6a5bfe19842e2f9` |

## Expected output

| Output | SHA-256 |
|---|---|
| `review118/band118.hbp` | `13fffe2499820b246408bed95de113a5d14a2c89d8622ecbeb24e6152b7b33ab` |

`-O` is byte-identical. No division operator and no rational-number library.

## What is certified

### B1 — the band width at level m is m factorial

A state of total flux `m` over the links of the slice has eigenvalue the product of `c_{n_i}/c_0` over its links, with the `n_i` summing to `m`. Over every partition of `m` the product is **largest** at the spread partition — `m` links at `n = 1`, giving exactly `beta^m` — and **smallest** at the single-part partition, one link carrying the whole flux, giving `c_m/c_0`. Both extremes are certified by enumeration over all partitions. The width the band needs is therefore

```
sigma_m  =  c_1^m / (c_0^{m-1} c_m)
```

and it is within one of `m!` at every level checked.

| level | sigma required (x 10^6) | m! | does SIGMA = 2 cover it? |
|---|---|---|---|
| 1 | 1000000 | 1 | yes |
| 2 | 1999999 | 2 | yes |
| 3 | 5999993 | 6 | **no** |
| 4 | 23999958 | 24 | **no** |
| 5 | 119999703 | 120 | **no** |
| 6 | 719997665 | 720 | **no** |
| 7 | 5039979659 | 5040 | **no** |

The multiplicities are computed twice — by the ballot formula and by iterating the fusion rule — and the two agree at every entry up to the truncation.

### B2 — the levels stop at six

Review 106's grading needs the level-`m` band clear of the level-`(m+1)` band, which is `sigma_m beta < 1`, that is `m! beta < 1`. The exact band test and that shorthand agree at every level. At `beta = 1/439`:

| level | m! beta (x 10^6) | bands separate? |
|---|---|---|
| 1 | 2277 | yes |
| 2 | 4555 | yes |
| 3 | 13667 | yes |
| 4 | 54669 | yes |
| 5 | 273348 | yes |
| 6 | **1640091** | **no** |

Separating levels up to `L` needs `beta < 1/L!`. The slice of Review 107 carries 192 plaquettes and so runs to level 192, which would need a coupling below `1/192!` — a denominator of **357 decimal digits**.

**What this does not say.** It does not say the spectral gap fails. A gap between level zero and level one is a statement about the bottom of the spectrum, and bands overlapping at level six do not touch it. What it does say is that Theorem S of Review 105, which sums over all levels, cannot take its level decomposition for granted above level five. **No replacement for that tail is supplied here.** It is recorded as open.

### B3 — Lemma V1's allowance at the band the model has

| sigma | level | allowance (x 10^6) | gain over 64/100 |
|---|---|---|---|
| 2 | 3 | 49326278 | 77 — *Review 116's published figure* |
| 6 | 3 | 33671931 | 52 |
| 24 | 4 | **12520427** | **19** — *at the levels Review 106 runs* |
| 120 | 5 | 2427105 | 3 |

Review 106's factor of **340 is withdrawn**; Review 116's correction to **77 is also withdrawn**. Both used `SIGMA = 2`.

### B4 — Lemma W2's premise, and the square root

Lemma W2 of Review 107 says a plaquette term acts as the identity unless it touches an excited link. By Lemma W1 of the same review a plaquette whose four links all sit at `n = 0` sends the state to one with those four links at `n = 1`, a level change of four. On the side-4 slice with one excited link, **188 of the 192 plaquettes touch no excited link and every one of them still moves the state**; at the vacuum the premise reads "at most zero terms act" while all 192 act.

What Review 107's program certifies is the incidence count, `#{p touching m links} <= 4m`. That is true and is pure lattice geometry, confirmed here independently at sides 2, 3, 4 and 5, where every link lies in exactly four plaquettes and no two plaquettes carry the same link quadruple. The step from incidence to "at most `4m` terms do anything" is neither proved nor certified in Review 107.

| side | N | distinct level-4 images | smallest c with (4c)^2 >= N |
|---|---|---|---|
| 2 | 24 | 24 | 2 |
| 3 | 81 | 81 | 3 |
| 4 | 192 | 192 | 4 |
| 5 | 375 | 375 | 5 |

The constant of (A2) carries the volume as the **square root of N**. The claim that it is volume-free is withdrawn.

### B5 — the withdrawal of Review 117's closing claim

Review 117's frozen receipt carries `last_of_the_audit_open_items=YES`, and its note and targets say "the last of the audit's open items". That was wrong when it was written. The audit's findings on Reviews 105, 106 and 107 carried **six** serious items; Review 117 closed **one**. The remaining five are taken up by this review (B1 to B4), by Review 119 (C1 to C5) and by Review 120 (D1 to D3).

**Review 117's frozen receipt is not rewritten.** The withdrawal stands beside it, as Review 112 stands beside Review 111 and Review 116 beside Review 106.

## Negative controls

Eight, all rejected. Each makes a claim **false** rather than removing a check that passes.

| Control | What it claims |
|---|---|
| `BAND_WIDTH_CONSTANT` | a constant width covers level three |
| `SINGLE_PART_NOT_THE_MINIMUM` | the spread partition is the minimiser |
| `LEVELS_SEPARATE_EVERYWHERE` | the bands separate at every level |
| `ALLOWANCE_UNCHANGED_BY_THE_BAND` | the allowance does not move with sigma |
| `VOLUME_FREE_CONSTANT` | a constant c = 1 covers (A2) at every side |
| `PLAQUETTES_UNTOUCHED_ACT_AS_IDENTITY` | the untouched plaquettes do nothing |
| `DISTINCT_QUADRUPLES_COLLIDE` | two plaquettes share a link quadruple |
| `WITHDRAWAL_ARITHMETIC` | Review 117 closed every serious item |

Six source mutations are replayed by the test, all caught. A mutation that only removes a passing check **never changes a passing run**, so every mutation here falsifies a claim instead.

## What is not claimed

The spectral gap is untouched. Theorems R and S of Review 105 are untouched. The arithmetic of Review 106's Theorem V is untouched. What is withdrawn is a band width, two factors quoted from it, a volume-free claim and a closing claim — not a theorem.
