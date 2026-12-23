# Review 82: replication targets and expected outputs (frozen before import)

Date: 2026-12-23.

**Status: Post-exploration replication, not a prospective prediction.**

This file and the two `.hbp` files in `review82/` are committed before any Review 82 program, test, workflow or note is in this repository. CI checks that order. The values come from project review 82 (written by an AI, Claude), from a separate reconstruction, and from a second AI reviewer that started without knowledge of the work (project review 84).

## Subject and class

**HOMOGENEOUS SU(2) Wilson action, four dimensions, 0 < β ≤ 1/2, periodic cubic slices of even side ≥ 4, fixed lattice spacing.** Class: **PROOF CANDIDATE**. The checked homogeneous endpoint in this repository stays at **β ≤ 17/50** (Review 72). It is not changed by this import.

## Bytes to be imported

| File | SHA-256 |
|---|---|
| `review82/half82.py` | `7b4750f1a0ef2ac806312c983690e0b820a1fec305c5a65d09fa6466059def2b` |
| `review82/recon82.py` | `5da1b3a7f1ec7af6287f9c2363c9f0b6502dfaf15b45b65b02ab9ccae49dc8b6` |

`half82.py` is the file that the second reviewer read. `recon82.py` is the integer-only form of the reconstruction of project review 83.

## Expected outputs

| Output | SHA-256 |
|---|---|
| `review82/half82.hbp` | `0735c531e5cfb85314ac049589afbb6c0927c2b3d6c49ae3bc2c72076c360ddb` |
| `review82/recon82.hbp` | `ed30187e8ffe914d7a57956e96fb673b71e7f18715f6e47f8708424a91e2b1c2` |

## Targets

**P1 (box number).** With e(2) = 2 log Z(2;4,4,4) − log Z(4;4,4,4): e(2) ≤ 359/10000 on 23 cells that cover (0, 1/2]. Largest value of exp e(2) − 1: at most 36500761/10⁹. Normal and `-O` outputs equal the receipt.

**P2 (gap).** From 359/10000: λ₁ ≤ (835/1000)·λ₀ on every slice (2n)³, n ≥ 2; 63 single rounds, then doublings.

**P3 (separate reconstruction).** `recon82.py` shares no code with `half82.py`. On 30 other cells the largest value is at most 36370006/10⁹. On the 2×2×2 slice it counts 12 states with E = 2, 54 neutral states with E = 4 and none with odd E ≤ 5.

**P4 (exact model for the doubling step).** In three-dimensional Z₂ gauge theory at surface weights 1/5, 1/2 and 4/5 the doubling step holds in all 96 cases on tori up to 2×4×4. Leaving out the flux term violates it.

**N1 (negative controls).** Each change is rejected for the stated reason:
- claiming 350/10000 for the box number: `cell`;
- extending the cells to β = 53/100: `cell`;
- claiming the rate 800/1000: `rate at n = 211`;
- leaving a hole in the cover: `cover`;
- one state fewer in the census: `states`.

## Scope

- The programs check numbers. The inequalities behind them are a written proof, reviewed by a second AI only. **No owner read of Review 82 is recorded. No external review.**
- Periodic cubic slices with even side only. No statement about other boundary conditions, about β > 1/2 or about the continuum.
- The continuum mass gap is OPEN.
