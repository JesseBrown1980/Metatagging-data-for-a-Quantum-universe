# Review 75: a special periodic model, and three results for the homogeneous action

Date: 2026-12-23. Source: the outside AI's draft [YM4-ternary75.pdf](YM4-ternary75.pdf) (22 December 2026) and its programs, byte for byte in [`review75/`](../review75/). Expected outputs were frozen at `bbc6bdf` before the import ([targets](REVIEW75-REPLAY-TARGETS.md)). **Post-exploration replication, not a prospective prediction.**

**The homogeneous volume-uniform record is unchanged: β ≤ 17/50 (Review 72).**

## Part 1. SPECIAL PERIODIC MODEL (not homogeneous Yang–Mills)

**The model.** In each 3⁴ cell of the lattice, 246 plaquettes carry β = 5/2 and the other 240 carry γ = 1/5000, by the coordinate rule on page 3 of the note. This is a different measure from the Wilson action at any single β.

| Statement | Evidence | Status |
|---|---|---|
| The strong plaquettes reduce to 202 reference variables per cell. Nine positive integer vectors bound every row: 0.964415 untilted, at most 0.984101 with time weight 3/2 on any axis, either sign | `periodic75.py`; `physical75.py` rebuilds 147,258 rows on the 9⁴ torus, 0 mismatches | MEASURED_PASS |
| Transfer bound over one period of three layers: norm ≤ 2/3 off the vacuum, so m ≥ log(3/2)/3 > 2/15, uniform in spatial volume, at fixed spacing | written argument on pages 3–7 of the note, on top of the integer rows | WRITTEN PROOF, AI-audited |
| Raising γ to 1/4000, or the time weight to 2, defeats this comparison | row minima 1.169918 and 1.023182 | MEASURED_PASS |

**What the strong plaquettes close (independent count, target P3).**
- No unit cube has all six faces strong: 0 of 26,244 on 9⁴.
- Every aligned side-3 cube has all 54 boundary faces strong: 324 of 324.

So with γ switched off, the model is still an interacting four-dimensional gauge theory on the coarse lattice, with plaquette weight w⁎⁹ (the ninth convolution power of the β = 5/2 weight). Its first character coefficient is below (317/625)⁹ < 0.0023, so that coarse theory is deep in strong coupling. The bound extends strong-coupling control to a perturbation of it. **It is not a step in β for the homogeneous theory.**

## Part 2. HOMOGENEOUS WILSON ACTION

| Statement | Evidence | Status |
|---|---|---|
| **Pointwise curvature fails.** At the field with every plaquette equal to −I, one transverse direction has Bakry–Émery quotient exactly 2 − 16β, which is negative for β > 1/8. Probability-weighted curvature arguments are not excluded | `transfer75.py`, tori of side 2, 4, 6, 8 | MEASURED_PASS; WRITTEN PROOF |
| **One 2³ spatial torus.** A sharper window for λ₁/λ₀: 0.005369 < λ₁/λ₀ < 0.037444 at β = 17/50, informative through β = 11/20. It supersedes the cruder window of [Wilson frame V1](WILSON-FRAME-V1.md) for β ≥ 1/10 | `transfer75.py`; separates the 12 winding loops from higher modes with a Hölder cover and a hypercontractive bound (Beckner) | MEASURED_PASS; WRITTEN PROOF, AI-audited |
| **Two cubes with a shared wall at β = 5/2** (isolated geometry): the trace covariance of two 3×3 loops lies between 2.626218513·10⁻⁹ and 2.626218514·10⁻⁹ | `join75.py`, two character cutoffs | MEASURED_PASS; diagnostic only |

| β | Lower edge | Upper edge |
|---|---|---|
| 1/10 | 0.000611 | 0.001148 |
| 1/5 | 0.002276 | 0.006212 |
| 13/40 | 0.005049 | 0.031110 |
| 1/3 | 0.005228 | 0.034485 |
| 17/50 | 0.005369 | 0.037444 |
| 2/5 | 0.006469 | 0.078619 |
| 1/2 | 0.007108 | 0.277711 |
| 11/20 | 0.006527 | 0.532230 |
| 3/5 | 0.005267 | above 1 |

Lower edges are rounded down and upper edges up. This is one spatial volume, so it does not test Review 72's volume-uniform statement.

## Replay

```
sh review75/replay.sh
python3 -B -m unittest tests.test_review75 -v
```

`replay.sh` is the outside AI's own script: five output pairs, normal and `-O`, and four negative controls. The test repeats these and adds the cube count.

## Review status

AI-audited (project reviews 75 and 76). No owner read of Review 75 is recorded. No external review. The steps most in need of a human reader are the three-layer transfer (page 7) and the use of Beckner's theorem (page 10).

**The homogeneous theory at β = 5/2 and the continuum mass gap are OPEN.**
