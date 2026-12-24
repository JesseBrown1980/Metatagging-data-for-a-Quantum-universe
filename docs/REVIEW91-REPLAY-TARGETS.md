# Review 91: replication targets and expected outputs (frozen before import)

Date: 2026-12-24.

**Status: Post-exploration replication, not a prospective prediction.**

This file and the two `.hbp` files in `review91/` are committed before any Review 91 program, test, workflow or note is in this repository. CI checks that order. The values come from project review 91 (written by an AI, Claude).

## Subject and class

**HOMOGENEOUS SU(2) Wilson action, four dimensions, 13/20 ≤ β ≤ 17/25, periodic cubic slices of even side ≥ 4, fixed lattice spacing.** It continues Reviews 82, 85, 88 and 90. Class: **PROOF CANDIDATE**. The checked homogeneous endpoint in this repository stays at **β ≤ 17/50** (Review 72). It is not changed by this import.

## Bytes to be imported

| File | SHA-256 |
|---|---|
| `review91/reach91.py` | `5c5d1c4b057aeadc74d4cc2417d1dd719b88a2543b4f3d940af07c2f08376656` |
| `review91/recon91.py` | `254a90925269c3a4c9698b98c7d98fcb109fb92f725c920dd7302103ed70a747` |

They use programs that are already here:

| File | SHA-256 | Used by |
|---|---|---|
| `review82/half82.py` | `7b4750f1a0ef2ac806312c983690e0b820a1fec305c5a65d09fa6466059def2b` | `reach91.py` |
| `review85/reach85.py` | `1d9506765b86c583d94a24a1784a09e0c746d08158325ef326ebc6bc5b04448d` | `reach91.py` |
| `review88/reach88.py` | `7ccfb6a907e4824d901f9b87f3fd746ea0fb8db9ba24e14b871575896c3ea41b` | `reach91.py` |
| `review90/reach90.py` | `57f6eb8f49b3a84a1cc3bc57b2069fcc1cf6097bd5ee6d2f920d18a052f311d0` | `reach91.py` |
| `review82/recon82.py` | `5da1b3a7f1ec7af6287f9c2363c9f0b6502dfaf15b45b65b02ab9ccae49dc8b6` | `recon91.py` |
| `review85/recon85.py` | `9c398b7582f79a9891e86d7e28178c17e39e094debce50e4ab65bc00e3d1ce01` | `recon91.py` |
| `review88/recon88.py` | `b9ddd02fa96ce7a9a10468c6107a25159fa3f5e71f84be2a096a3b40e13d141d` | `recon91.py` |
| `review90/recon90.py` | `9ecc1919db91fba8056ab51ab64af95808df9d30067e3a607b05064b826f5f90` | `recon91.py` |

The two chains share no code.

## Expected outputs

| Output | SHA-256 |
|---|---|
| `review91/reach91.hbp` | `f14c77a5c04660892ab3a6d7f15545e2f2184516101c60a314b7297063bfb560` |
| `review91/recon91.hbp` | `0232f726fd123fc5f63c0b790abddd8ca6539331ae48c8217a0c025fe3af6487` |

## Targets

**P1 (box number).** e(2) ≤ 359/10000 on 11 cells covering [13/20, 27/40], and e(2) ≤ 408/10000 on 4 cells covering [27/40, 17/25]. Largest values of exp e(2) − 1: at most 36431/10⁶ and 41590/10⁶. Normal and `-O` outputs equal the receipt.

**P2 (gap).** On every slice (2n)³, n ≥ 2: λ₁ ≤ (835/1000)·λ₀ for 13/20 ≤ β ≤ 27/40, after 63 single rounds; λ₁ ≤ (91/100)·λ₀ for 27/40 ≤ β ≤ 17/25, after 124 single rounds.

**P3 (separate reconstruction).** `recon91.py` gives at most 36227491/10⁹ and 40701468/10⁹ on 11 + 4 other cells, and the same numbers of rounds. It finds 54, 36, 20 and 6 states on the slices with 0 to 3 open directions by enumeration.

**P4 (Lemma D in an exact model).** Z₂ gauge theory at activities 1/20, 4/25 and 1/4: the weight with the time direction open equals the weight of the next level, exactly, for each level. Each remainder R_j is positive and lies below its bound.

**N1 (negative controls).** Each change is rejected for the stated reason:
- the old bound for x, claiming 400/10000, or wrong weights in Lemma D: `cell`;
- leaving out the start of the interval: `cover`;
- claiming the rate 87/100: `rate at n = 99`;
- wrong plaquettes on the open slices: `states`.

## Scope

- The programs check numbers. The inequalities behind them are a written proof.
- **Review:** written by an AI and checked by the same AI. No second AI reviewer, no owner read, no reading by others and no external review of Review 91 are recorded.
- Periodic cubic slices with even side only, β ≤ 17/25, fixed spacing.
- The continuum mass gap is OPEN.
