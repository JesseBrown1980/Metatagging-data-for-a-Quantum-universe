# Review 75: replication targets and expected outputs (frozen before import)

Date: 2026-12-23.

**Status: Post-exploration replication, not a prospective prediction.**

This file and the five expected outputs in `review75/` are committed before any Review 75 program, test, workflow or PDF is in this repository. CI checks that order. The values come from the outside AI's draft *YM4-ternary75.pdf* (22 December 2026), its programs, and one local replay (project review 75).

## Two separate subjects

Review 75 contains results about two different things. They are kept apart everywhere in this repository.

| Class | What it covers | Programs |
|---|---|---|
| **SPECIAL PERIODIC MODEL** | An inhomogeneous Wilson-type measure: in each 3⁴ cell, β = 5/2 on 246 plaquettes and γ = 1/5000 on the other 240. **It is not homogeneous Yang–Mills at any coupling.** | `periodic75.py`, `physical75.py` |
| **HOMOGENEOUS WILSON ACTION** | A curvature obstruction, a window for λ₁/λ₀ on one 2³ spatial torus, and an isolated two-cube covariance at β = 5/2 | `transfer75.py`, `join75.py` |

The homogeneous volume-uniform record stays at **β ≤ 17/50** (Review 72). Nothing in Review 75 changes it.

## Bytes to be imported

| File | SHA-256 |
|---|---|
| `review75/periodic75.py` | `ade0e755a0fea0042b316b9079932892dd8649ab3f2f02a71dac21553a1b5116` |
| `review75/physical75.py` | `bbd792c5ce91cb780ee391876848edab7b1e78057f18f2be4a4652c5b515d98e` |
| `review75/transfer75.py` | `0f1e2d000e462d00c4d50ca01083b5232ccf39f9d21595c09d1ad0b84e253509` |
| `review75/join75.py` | `bd74c93b4024f5bf52f267c2d6ba876baec88fd27b541dc6aa8d1e9a731133f1` |
| `review75/replay.sh` | `86ec827e6549bb66b699193e6ef96f9f37d999249441c997327e4cd66e573016` |
| `docs/YM4-ternary75.pdf` | `cdac33bea1d1ccd5128fd86480595fd66593054b73832762274d149dc9a073dc` |

## Expected outputs (committed with this file)

| File | SHA-256 |
|---|---|
| `review75/periodic75.hbp` | `ab5713e82827755f8869de15d97136af47547f6781accc92acfa49081b573d48` |
| `review75/periodic75-weights.hbp` (output of `--weights`; read by `physical75.py`) | `69db65f161c710da428148eb0e572cb5a631a6a32b988c6c10fe9471684bb54a` |
| `review75/physical75.hbp` | `cbbe49e2d55adfcbec1e2ed4ac16a1eb77e19e2d6c606820d4c0e4b0042dc8dc` |
| `review75/transfer75.hbp` | `5d365e382aa19832e8ecf7d34e760800af4310d51184d2b3ed82c18b805324e9` |
| `review75/join75.hbp` | `d647036cecba696c386818ac6b6e9e89fb5f31e7ba018e9c0bf5e7c30abcb590` |

## Targets

**P1 (periodic model).** Normal and `-O` outputs equal the receipts. The untilted row maximum is below 965/1000 and the eight tilted ones below 985/1000, with peak `984100014705`/10¹². `physical75.py` rebuilds 147,258 rows on the 9⁴ torus with 0 mismatches.

**P2 (periodic model, controls inside the checker).** γ = 1/4000 and time weight z = 2 both give row minima above 1.

**P3 (periodic model, what the strong plaquettes close).** An independent count on 9⁴, not part of the received files, must give:
- unit cubes with all six faces at 5/2: **0 of 26,244**;
- aligned side-3 cubes with all 54 boundary faces at 5/2: **324 of 324**.

So switching the small couplings off leaves an interacting four-dimensional theory on the coarse lattice. It does not leave a solvable model.

**H1 (homogeneous, curvature).** The transverse vector at the all-negative field gives the quotient 2 − 16β on tori of side 2, 4, 6 and 8.

**H2 (homogeneous, one 2³ spatial torus).** At β = 17/50, 5369071267/10¹² < λ₁/λ₀ < 37443282659/10¹². The upper edge stays below 1 through β = 11/20 and not at 3/5.

**H3 (homogeneous, isolated two cubes at 5/2).** The side-3 trace covariance lies in [2626218513, 2626218514]/10¹⁸.

**N1 (negative controls).** The four changes in `replay.sh` are rejected for these reasons: `fresh integration link`, `horizontal`, `disk upper`, `physical row threshold`.

## Scope

- These are integer checks of finite geometry and inequalities. The analytic steps are a written proof, audited by AI only. No owner read of Review 75 is recorded, and there is no external review.
- The transfer bound m ≥ log(3/2)/3 is about the special periodic model, at fixed lattice spacing.
- The homogeneous theory at β = 5/2 and the continuum mass gap are OPEN.
