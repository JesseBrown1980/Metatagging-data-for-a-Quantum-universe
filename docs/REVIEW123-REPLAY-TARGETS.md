# Review 123: replication targets and expected output (frozen before import)

This file and `review123/routes123.hbp` are committed before the Review 123 program, test, workflow or note is in this repository. CI checks that order.

## Classification, fixed before import

| Class | Atlas node | Rule |
|---|---|---|
| **COMPARISON OF THE TWO ROUTES**. The per-excitation route of Reviews 105 to 107 stops at box-number scale 5, and the coupling it needs grows as the three-halves power of the scale | `YM4-ROUTES-R123` | Status DRAFT_CHECKED. Its scope must say that **identifying Review 107's slice with the spatial torus of the box number is a stated modelling choice and not proved**, that **the scales at which the box number is believed to cross its thresholds are floating-point reconnaissance outside both repositories and no conclusion depends on them**, and that **this review does not claim the two routes cannot meet**. **No status promotion**; `YM4-LANDING-R94` and `YM4-BRIDGE-R89` stay CONDITIONAL and the checked homogeneous endpoint stays at **beta <= 17/50** |

**How this was found.** By asking, for the first time, whether the two routes the project maintains can reach the same scales.

**Review level.** Written by an AI and checked by the same AI. No human review and no external review are recorded.

**Classification, fixed before import.** A comparison of reach. It does not advance the open question; it makes the open question sharper.

## Bytes to be imported

| File | SHA-256 |
|---|---|
| `review123/routes123.py` | `9fe7768bd092a95c665650c375345115f072ab186ba95f13df18776292a5a882` |

## Expected output

| Output | SHA-256 |
|---|---|
| `review123/routes123.hbp` | `00e8b57d6142207e7452f20be8721a6d2989f4ae5e8923305f823981ff71f6a2` |

`-O` is byte-identical. No division operator and no rational-number library.

## G1 — the two routes compared at matching spatial geometry

The box number at scale `s` is built on a spatial torus of side `2s`, whose periodic slice carries

```
N = 3 (2s)^3 = 24 s^3
```

plaquettes. At `s = 2` that is **192** — exactly the slice Review 107 uses. The geometry is rebuilt from scratch at sides 2 to 6: the plaquette count, the four-plaquette incidence of every link, and the distinctness of every link quadruple.

**Identifying Review 107's slice with the box number's spatial torus is a modelling choice, stated and not proved here.** What is certified is the arithmetic that follows from it.

## G2 — the per-excitation route is exhausted at scale 5

At the `beta = 1/439` the reviews use, Review 105's budget admits `alpha >= 1` at:

| s | 1 | 2 | 3 | 4 | 5 | **6** |
|---|---|---|---|---|---|---|
| N | 24 | 192 | 648 | 1536 | **3000** | **5184** |
| carried | yes | yes | yes | yes | **yes** | **no** |

By exact integer bisection, at the review's own frozen constants.

## G3 — the coupling the route needs grows as s^(3/2)

| s | N | smallest `1/beta` needed | vs the 439 the reviews use |
|---|---|---|---|
| 2 | 192 | 99 | 0.225x |
| 5 | 3000 | 392 | 0.892x |
| 6 | 5184 | 515 | 1.173x |
| 11 | 31944 | 1277 | 2.908x |
| 13 | 52728 | **1640** | **3.735x** |
| 14 | 65856 | 1833 | 4.175x |

Bracketed by integer comparison on squares:

```
34 s^(3/2)  <=  1/beta required  <=  36 s^(3/2)
```

This is Review 120's `alpha ∝ N^(-1/2)` read backwards: the budget fixes `alpha^T N`, and `N = 24 s^3`.

## G4 — nothing in the repository certifies that the two routes meet

The per-excitation route stops at `s = 5`. **No certified measurement in either repository puts the box number below its registered threshold `359/10000`, or below Review 114's composed demand `7957/10^6`, at any scale the per-excitation route can carry.**

The scales at which the box number is *believed* to cross — about 11 and about 13 — come from **floating-point reconnaissance outside both repositories**. They are recorded as stated inputs and **no conclusion here depends on them**; a control verifies that moving them leaves every certified number unchanged.

Taking them at face value, the shortfall is 6 and 8 in `s`, and a factor of **17 in volume** at the composed crossing.

**This review does not claim the routes cannot meet.** It claims that at the coupling the reviews use they demonstrably do not, and it gives the condition under which they would. A control verifies that a weak enough coupling — `1/beta = 1640` — does carry `s = 13`.

## G5 — the condition is now a number, and it points at hypothesis (H)

For the per-excitation route to carry scale `s`, the blocking chain must deliver a coupling at least as weak as about `35 s^(3/2)`. To carry `s = 13` it must reach `1/beta` of about **1640**, which is **3.7 times weaker** than the `1/439` the reviews use.

Whether finitely many blocking steps deliver such a coupling is exactly **hypothesis (H)** — `YM4-27`, OPEN and untouched.

> The comparison converts "do the two routes meet?" into a single checkable condition on (H).

## Negative controls

Eight, all rejected.

| Control | What it claims |
|---|---|
| `ROUTE_REACHES_THE_CROSSING` | the route carries the composed crossing scale |
| `SCALE_SIX_IS_CARRIED` | scale six fits the budget |
| `COUPLING_DOES_NOT_GROW` | the required coupling is flat in the scale |
| `LINEAR_LAW_INSTEAD_OF_THREE_HALVES` | the requirement grows as `s`, not `s^(3/2)` |
| `GEOMETRY_COUNT_WRONG` | the slice at side `2s` does not carry `24 s^3` plaquettes |
| `REVIEW_107_SLICE_MISMATCH` | the correspondence misses Review 107's slice |
| `CERTIFIED_RESULTS_DEPEND_ON_THE_RECONNAISSANCE` | the certified numbers move when the stated crossings move |
| `NO_COUPLING_CARRIES_THE_CROSSING` | no coupling lets the route carry `s = 13` |

Eight source mutations are replayed by the test, all caught.

**Two controls written first were vacuous** — they raised unconditionally and witnessed nothing — and were replaced before freezing by the last two above, which bite on real behaviour. A control that fires on untampered input tests nothing.

## What is not claimed

Nothing here touches the spectral gap, the continuum limit, or hypothesis (H) itself. The reconnaissance crossing scales are not certified. The modelling identification in G1 is not proved.
