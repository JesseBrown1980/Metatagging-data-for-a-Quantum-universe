# Reviews 89 and 90: replication targets and expected outputs (frozen before import)

Date: 2026-12-23.

**Status: Post-exploration replication, not a prospective prediction.**

This file and the `.hbp` files in `review89/` and `review90/` are committed before any Review 89 or 90 program, test, workflow or note is in this repository. CI checks that order. The values come from project reviews 89 and 90 (written by an AI, Claude).

## Subject and class

**Review 90. HOMOGENEOUS SU(2) Wilson action, four dimensions, 16/25 ≤ β ≤ 33/50, periodic cubic slices of even side ≥ 4, fixed lattice spacing.** It continues Reviews 82, 85 and 88. Class of Review 90: **PROOF CANDIDATE**.

**Review 89. An implication:** if one box of fixed physical size ℓ satisfies e ≤ 1/25 at all small spacings, every continuum limit has a unique vacuum and a mass gap of at least 1/(5ℓ). Class of Review 89: **CONDITIONAL**. The hypothesis is open.

The checked homogeneous endpoint in this repository stays at **β ≤ 17/50** (Review 72). It is not changed by this import.

## Bytes to be imported

| File | SHA-256 |
|---|---|
| `review89/bridge89.py` | `468842f7301f33f2b931fda90d8bcf673ae4d4d39339fcb8c5a293598d888b5a` |
| `review90/reach90.py` | `57f6eb8f49b3a84a1cc3bc57b2069fcc1cf6097bd5ee6d2f920d18a052f311d0` |
| `review90/recon90.py` | `9ecc1919db91fba8056ab51ab64af95808df9d30067e3a607b05064b826f5f90` |
| `review90/surfaces90.py` | `55409c25a31e8bfb79f50fb0d6e1ff42a8eb5ccb08fefe6a400d6aad8c9e2a1c` |

They use programs that are already here:

| File | SHA-256 | Used by |
|---|---|---|
| `review82/half82.py` | `7b4750f1a0ef2ac806312c983690e0b820a1fec305c5a65d09fa6466059def2b` | `reach90.py` |
| `review85/reach85.py` | `1d9506765b86c583d94a24a1784a09e0c746d08158325ef326ebc6bc5b04448d` | `reach90.py` |
| `review88/reach88.py` | `7ccfb6a907e4824d901f9b87f3fd746ea0fb8db9ba24e14b871575896c3ea41b` | `reach90.py` |
| `review82/recon82.py` | `5da1b3a7f1ec7af6287f9c2363c9f0b6502dfaf15b45b65b02ab9ccae49dc8b6` | `recon90.py` |
| `review85/recon85.py` | `9c398b7582f79a9891e86d7e28178c17e39e094debce50e4ab65bc00e3d1ce01` | `recon90.py` |
| `review88/recon88.py` | `b9ddd02fa96ce7a9a10468c6107a25159fa3f5e71f84be2a096a3b40e13d141d` | `recon90.py` |

The two chains share no code.

## Expected outputs

| Output | SHA-256 |
|---|---|
| `review89/bridge89.hbp` | `451f2d82562026e8549d03c04d59f6050d7c821a01ed05431db171b39644ebcd` |
| `review90/reach90.hbp` | `4ed1a9dd496332025e3cc7cb936559a3f5e80f329601d4213326b3fd33e044d0` |
| `review90/recon90.hbp` | `869e4440523bb253e5b139c909cc563773442ec5b8911004dc78ffe429cce935` |
| `review90/surfaces90.hbp` | `4ef6cbfad6d4322e1d5b58950365ec910624927fb084008eca0640839e9f6e5d` |

## Targets

**P1 (box number).** e(2) ≤ 359/10000 on 4 cells covering [16/25, 13/20], and e(2) ≤ 408/10000 on 4 cells covering [13/20, 33/50]. Largest values of exp e(2) − 1: at most 33921/10⁶ and 41522/10⁶. Normal and `-O` outputs equal the receipt.

**P2 (gap).** On every slice (2n)³, n ≥ 2: λ₁ ≤ (835/1000)·λ₀ for 16/25 ≤ β ≤ 13/20, after 63 single rounds; λ₁ ≤ (91/100)·λ₀ for 13/20 ≤ β ≤ 33/50, after 124 single rounds.

**P3 (separate reconstruction).** `recon90.py` gives at most 32989967/10⁹ and 40769554/10⁹ on 5 + 5 other cells, and the same numbers of rounds. It finds 48 plaquettes on (4,2,2), 32 of them with the long side, and 256 cubes on (4,4,2,2) by enumeration.

**P4 (Lemma C in an exact model).** Z₂ gauge theory on the periodic 4×2×2 lattice at activities 1/20, 4/25 and 1/4: both insertion bounds hold for all 96 values tested at each activity (eight centre twists). Without the twist factors they fail. The mean over the twists and the largest twist respect the bounds w and v.

**P5 (Review 89, trace estimates).** On 2000 integer examples the three estimates of the torus corrections hold, 6000 inequalities, no failure.

**P6 (Review 89, constants).** τ = 29/25, starting radius 2042/100000, rate at least 1/(5s) for every s ≥ 10; the exact rounds from s = 10, 16 and 25 stay above it.

**P7 (surfaces).** Closed surfaces through one plaquette of Z⁴: 4, 60 and 320 with area 6, 10 and 12. Two surfaces of area 10 and 6 without a common plaquette: product of the weights 16u¹⁶, true weight 32u¹⁶.

**N1 (negative controls).** Each change is rejected for the stated reason:
- the old bound for the torus (4,4,2,2), or claiming 400/10000: `cell`;
- leaving out the start of the interval: `cover`;
- claiming the rate 87/100: `rate at n = 99`;
- a wrong number of plaquettes: `counts`;
- a wrong Haar integral: `Haar integral`;
- τ = 23/20: `tau`; a smaller starting radius: `seed`.

## Scope

- The programs check numbers. The inequalities behind them are written proofs.
- **Review:** written by an AI and checked by the same AI. **No second reviewer, no owner read and no external review of Reviews 89 and 90 are recorded.** Of the reviews they build on, 82 and 85 had a second AI reviewer, 88 had none.
- Review 90: periodic cubic slices with even side only, β ≤ 33/50, fixed spacing.
- Review 89: nothing is claimed about its hypothesis at small spacing.
- The continuum mass gap is OPEN.
