# Review 85: replication targets and expected outputs (frozen before import)

Date: 2026-12-23.

**Status: Post-exploration replication, not a prospective prediction.**

This file and the two `.hbp` files in `review85/` are committed before any Review 85 program, test, workflow or note is in this repository. CI checks that order. The values come from project review 85 (written by an AI, Claude) and from a second AI reviewer that started without knowledge of the work (project review 86).

## Subject and class

**HOMOGENEOUS SU(2) Wilson action, four dimensions, 1/2 ≤ β ≤ 57/100, periodic cubic slices of even side ≥ 4, fixed lattice spacing.** It continues Review 82, which covers 0 < β ≤ 1/2. Class: **PROOF CANDIDATE**. The checked homogeneous endpoint in this repository stays at **β ≤ 17/50** (Review 72). It is not changed by this import.

## Bytes to be imported

| File | SHA-256 |
|---|---|
| `review85/reach85.py` | `1d9506765b86c583d94a24a1784a09e0c746d08158325ef326ebc6bc5b04448d` |
| `review85/recon85.py` | `9c398b7582f79a9891e86d7e28178c17e39e094debce50e4ab65bc00e3d1ce01` |

- `reach85.py` uses the series of `review82/half82.py` (`7b4750f1a0ef2ac806312c983690e0b820a1fec305c5a65d09fa6466059def2b`), which is already here.
- `recon85.py` uses elementary parts of `review82/recon82.py` (`5da1b3a7f1ec7af6287f9c2363c9f0b6502dfaf15b45b65b02ab9ccae49dc8b6`), which shares no code with `half82.py`.
- `reach85.py` is the file that the second reviewer read, plus the check of the factor 11/5 that the reviewer asked for. Its output did not change.
- `recon85.py` is new. It was written after review 86 and has not been read by the second reviewer.

## Expected outputs

| Output | SHA-256 |
|---|---|
| `review85/reach85.hbp` | `253cfc954c517fb1b9fe4dfb18dd7f3c2da0c59212cce97f113b2f1fa7acbec8` |
| `review85/recon85.hbp` | `c413f6514ab84c960500cf9332add5318155908b455007e6ce8387fcc70aee00` |

## Targets

**P1 (box number).** With e(2) = 2 log Z(2;4,4,4) − log Z(4;4,4,4): e(2) ≤ 359/10000 on 9 cells covering [1/2, 14/25], and e(2) ≤ 408/10000 on 9 cells covering [14/25, 57/100]. Largest values of exp e(2) − 1: at most 34358/10⁶ and 41584/10⁶. Normal and `-O` outputs equal the receipt.

**P2 (gap).** On every slice (2n)³, n ≥ 2: λ₁ ≤ (835/1000)·λ₀ for 1/2 ≤ β ≤ 14/25, after 63 single rounds; λ₁ ≤ (91/100)·λ₀ for 14/25 ≤ β ≤ 57/100, after 124 single rounds.

**P3 (separate reconstruction).** `recon85.py` gives at most 34484397/10⁹ and 41434071/10⁹ on 10 + 10 other cells, and the same numbers of rounds. It derives the sums of sup|s|² from the link graphs: 84, 16, 80 on the 2×2 slice and 492, 64, 288 on the 2×2×2 slice for charges in no, one and two directions, and no state with three charges at energy 4.

**P4 to P6 (exact model for the three new steps).** Three-dimensional Z₂ gauge theory at surface weights 1/5, 1/2 and 4/5:
- P4: Z(four steps) ≥ (Z(two free layers)/Z(slice))⁴ on the slices 2×2 and 2×4;
- P5: the slab with sides (2 free, 4, 4) is at most the sum of the fourth powers of its two flux weights at sides (2 free, 2, 2);
- P6: the improved flux-free weights of the tori (2,2,2) and (2,2,4), and the doubling step that subtracts them. Control: subtracting the square of the improved weight is too much at the weights 1/5 and 1/2.

**N1 (negative controls).** Each change is rejected for the stated reason:
- claiming 407/10000: `cell`;
- extending the cells to β = 913/1600: `cell`;
- claiming the rate 87/100: `rate at n = 99`;
- leaving a hole in the cover: `cover inside`;
- dropping the six side plaquettes from the hypercube: `cell`;
- using 1 for the flux-free weights: `cell`;
- a wrong polynomial for the factor 11/5: `factor 11/5`;
- a wrong supremum for two lines in the census: `neutral states, 2x2`.

## Scope

- The programs check numbers. The inequalities behind them are a written proof.
- Review: a second AI reviewer re-derived every inequality and found three small gaps, all closed; no number changed (project review 86).
- **Owner read:** Jesse Brown, the repository owner, stated on 23 December 2026 that he reviewed project reviews 85 and 86 as a human and agrees. This is inside the project. **No external review.**
- Periodic cubic slices with even side only. No statement about other boundary conditions, about β > 57/100 or about the continuum.
- The continuum mass gap is OPEN.
