# Review 125: replication targets and expected output (frozen before import)

This file and `review125/core125.hbp` are committed before the Review 125 program, test, workflow or note is in this repository. CI checks that order.

## Classification, fixed before import

| Class | Atlas node | Rule |
|---|---|---|
| **INDEPENDENT RE-DERIVATION OF AN ANALYTIC CORE, PLUS A MARGIN MAP**. The combinatorics and exponent bookkeeping of Review 82 §§3–7 and Review 85 §§2–4 rebuilt from scratch, and the published margins located cell by cell | `YM4-CORE-R125` | Status DRAFT_CHECKED. Its scope must say that **the standing exposure is NOT discharged, because three AI readings are not a human reading**, that **the charged-state censuses of Review 85 §3 are not independently verified here**, and that **the margin map is a measurement made by replaying the repository's own scripts and is not certified by this program**. **No status promotion**; `YM4-LANDING-R94` and `YM4-BRIDGE-R89` stay CONDITIONAL and the checked homogeneous endpoint stays at **beta <= 17/50** |

**How this was found.** By attacking the one item the project has carried as its largest unhedged risk, rather than preparing it for someone else to read.

**Review level.** Written by an AI and checked by the same AI, against prose written by an AI and re-derived by a sibling AI. **No human review and no external review are recorded, and this review does not supply one.**

**Classification, fixed before import.** A re-derivation and a measurement. It does not advance the open question.

## Bytes to be imported

| File | SHA-256 |
|---|---|
| `review125/core125.py` | `d63f3de13fd417e96e995e8d525fb458f7bdb21679b7817cea49cfe7c8ba9f8e` |

## Expected output

| Output | SHA-256 |
|---|---|
| `review125/core125.hbp` | `6e9b899306135c18fbdd18898699defc2c484d1825908b32d6490ecb1a4ddb3e` |

`-O` is byte-identical. No division operator and no rational-number library.

## J1 — the census of Review 82, rebuilt from the lattice

The 2³ slice is constructed site by site and the gauge-invariant states classified without reading `recon82.py`:

| | count | rebuilt here |
|---|---|---|
| plaquettes | 24 | **24** |
| winding lines | 12 (4 per direction) | **12, 4 per direction** |
| pairs of **parallel** lines | 18 | **18** |
| — of which neighbours / diagonal | 12 / 6 | **12 / 6** |
| pairs in **different** directions | excluded | **48, excluded** |

```
24*4 + 18*16 + 12*9 = 492
```

which is Review 82's constant. The 48 cross-direction pairs are excluded because they carry charge in **both** directions: the centre element acts on the spin-n/2 representation by `(-1)^n`, so a label-one line is charged and a label-two line is not.

The 2² slice likewise gives 4 plaquettes, 2 parallel pairs and 4 lines — **10 states**, sum `4*4 + 2*16 + 4*9 = 84`, which is Review 85's constant.

## J2 — the exponent chain of Review 85, rebuilt from the recursion

Each Rayleigh step multiplies the exponent by four, applied to the four directions in turn: **4, 16, 64, 256**. Composing them gives

```
Z(4^4)  >=  H^256 · C^-256 · R^-64 · P^-16 · T^-4
```

derived here rather than quoted.

## J3 — the normalisation of Review 85, rebuilt plaquette by plaquette

Each box counted independently, an open side carrying one plaquette fewer per direction:

| box | plaquettes |
|---|---|
| H, hypercube 2free⁴ | **24** |
| C, cube 2free³ | **6** |
| R, ring (2free, 2free, 4) | **20** |
| P, slab (2free, 4, 4) | **64** |
| T, torus (4, 4, 4) | **192** |

```
256*24 − 256*6 − 64*20 − 16*64 − 4*192  =  1536
```

which is exactly the plaquette count of the 4⁴ torus, so the normalising factors cancel as the note claims.

## J4 — the crossing-pair bound of Review 85, rebuilt from the quaternions

With `A = (a0, a)` and `B = (b0, b)` unit quaternions, `chi_1(A) = 2a0` and `chi_1(AB) = 2(a0b0 − a·b)`, so the two states span the same plane as `a0b0` and `a·b`. Under Haar every quaternion component has second moment `1/4`, which makes `4a0b0` and `−4(a·b)/sqrt(3)` orthonormal. Hence

```
sum |s|^2  =  16( a0^2 b0^2 + (a·b)^2 / 3 )
```

and after Cauchy–Schwarz this is **bilinear in `a0^2` and `b0^2`**, so its maximum is at a corner. The corner values are `1, 0, 0, 3` over 3 — maximum **1** — giving the bound **16**.

## J5 — what this does not do

- The **charged-state censuses of Review 85 §3** — kinked loops, diagonal loops, crossing-pair counts — are **not independently verified here**; they rest on that review's own enumeration.
- The numeric chain is **not re-run**; it is already exact integer arithmetic under test.
- The margin map below is **a measurement, not certified by this program**.
- **The standing exposure is not discharged. Three AI readings are not a human reading.**

## The margin map (measured, not certified here)

Produced by replaying the repository's own exact-integer scripts with the four 2⁴-torus flux weights inflated by a factor, bisecting on the largest factor each cell still tolerates.

**Review 82** (`half82.py`, 23 cells over `0 < beta <= 1/2`):

| beta cell | tolerance |
|---|---|
| every cell up to 390/800 = 0.4875 | **≥ 20 %** |
| [390, 392]/800 | 19.21 % |
| [392, 394]/800 | 14.16 % |
| [394, 396]/800 | 9.30 % |
| [396, 398]/800 | 4.62 % |
| **[398, 400]/800 = [0.4975, 0.5]** | **0.1131 %** |

**Review 85** (`reach85.py`, 18 cells over `1/2 <= beta <= 57/100`):

| beta cell | tolerance |
|---|---|
| up to 862/1600 = 0.5387 | **≥ 20 %** |
| 0.5450 | 10.13 % |
| 0.5600 | 3.02 % |
| 0.5687 | 0.76 % |
| **[911, 912]/1600 = [0.5694, 0.57]** | **0.0684 %** |

**The exposure is not a property of the result; it is a property of the last cell.** In both reviews the margin is about twenty per cent across the bulk of the range and collapses only where the range was deliberately pushed to its limit. **The checked homogeneous endpoint `beta <= 17/50 = 0.34` sits in a cell with about twenty per cent of slack**, not a tenth of a per cent.

The consequence for risk: a small numerical slip in the analytic core costs **range**, not the result — a 0.1 % error would cost the last cell, a 5 % error everything above `beta ≈ 0.545`. A **structural** slip — a wrong combinatorial constant or a missing term — would break it everywhere, and it is exactly those constants that J1 to J4 rebuild and confirm.

## Negative controls

Eight, all rejected.

| Control | What it claims |
|---|---|
| `CROSS_DIRECTION_PAIRS_COUNTED_AS_NEUTRAL` | the 48 cross-direction pairs join the neutral census |
| `NEIGHBOUR_DIAGONAL_SPLIT_REVERSED` | 6 neighbours and 12 diagonal |
| `LABEL_TWO_LINE_CHARGED` | a label-two line is charged |
| `OPEN_SIDE_COUNTED_AS_PERIODIC` | an open side carries as many plaquettes as a periodic one |
| `NORMALISATION_DOES_NOT_CANCEL` | the alternating sum misses the torus count |
| `EXPONENTS_DOUBLE_INSTEAD_OF_QUADRUPLE` | the Rayleigh exponents double |
| `CROSSING_BOUND_EXCEEDS_SIXTEEN` | the crossing pair can exceed 16 |
| `CENSUS_OF_THE_SQUARE_SLICE` | the 2² slice sums to 84 by a different split |

Eight source mutations are replayed by the test, all caught.
