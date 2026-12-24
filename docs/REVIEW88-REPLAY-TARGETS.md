# Review 88: replication targets and expected outputs (frozen before import)

Date: 2026-12-23.

**Status: Post-exploration replication, not a prospective prediction.**

This file and the two `.hbp` files in `review88/` are committed before any Review 88 program, test, workflow or note is in this repository. CI checks that order. The values come from project review 88 (written by an AI, Claude).

## Subject and class

**HOMOGENEOUS SU(2) Wilson action, four dimensions, 14/25 ≤ β ≤ 13/20, periodic cubic slices of even side ≥ 4, fixed lattice spacing.** It continues Reviews 82 and 85. Class: **PROOF CANDIDATE**. The checked homogeneous endpoint in this repository stays at **β ≤ 17/50** (Review 72). It is not changed by this import.

## Bytes to be imported

| File | SHA-256 |
|---|---|
| `review88/reach88.py` | `7ccfb6a907e4824d901f9b87f3fd746ea0fb8db9ba24e14b871575896c3ea41b` |
| `review88/recon88.py` | `b9ddd02fa96ce7a9a10468c6107a25159fa3f5e71f84be2a096a3b40e13d141d` |

They use programs that are already here:

| File | SHA-256 | Used by |
|---|---|---|
| `review82/half82.py` | `7b4750f1a0ef2ac806312c983690e0b820a1fec305c5a65d09fa6466059def2b` | `reach88.py` |
| `review85/reach85.py` | `1d9506765b86c583d94a24a1784a09e0c746d08158325ef326ebc6bc5b04448d` | `reach88.py` |
| `review82/recon82.py` | `5da1b3a7f1ec7af6287f9c2363c9f0b6502dfaf15b45b65b02ab9ccae49dc8b6` | `recon88.py` |
| `review85/recon85.py` | `9c398b7582f79a9891e86d7e28178c17e39e094debce50e4ab65bc00e3d1ce01` | `recon88.py` |

The two chains share no code.

## Expected outputs

| Output | SHA-256 |
|---|---|
| `review88/reach88.hbp` | `5a515e78f28c8cecabb89a5b0da131db1f01072549250a08c4bd066a579779a1` |
| `review88/recon88.hbp` | `4502ec4336774105f730ce14814f5b6d4d94156630dcef0835b9fa197e31b902` |

## Targets

**P1 (box number).** e(2) ≤ 359/10000 on 10 cells covering [14/25, 16/25], and e(2) ≤ 408/10000 on 7 cells covering [16/25, 13/20]. Largest values of exp e(2) − 1: at most 35188/10⁶ and 41630/10⁶. Normal and `-O` outputs equal the receipt.

**P2 (gap).** On every slice (2n)³, n ≥ 2: λ₁ ≤ (835/1000)·λ₀ for 14/25 ≤ β ≤ 16/25, after 63 single rounds; λ₁ ≤ (91/100)·λ₀ for 16/25 ≤ β ≤ 13/20, after 124 single rounds.

**P3 (separate reconstruction).** `recon88.py` gives at most 35392951/10⁹ and 41364158/10⁹ on 10 + 8 other cells, and the same numbers of rounds. It finds 54 neutral states of energy 4, 4 winding lines and 16 kinked loops per direction by enumeration.

**P4 (Lemma A in an exact model).** Z₂ gauge theory on the 2×2×2 slice at activities 1/20, 4/25 and 1/4: the bound holds for all 3932 matrix elements tested at each activity (four centre twists). Without its remainder it fails.

**P5 (Lemma B in the same model).** The diagonal kernel of every charge vector is at most the new bound, and the new bound is below the bound over all charges.

**N1 (negative controls).** Each change is rejected for the stated reason:
- claiming 407/10000: `cell`;
- claiming the rate 87/100: `rate at n = 99`;
- leaving out the start of the interval: `cover`;
- the old block bound, the kernel bound over all charges, kinked loops by the supremum, or the remainder without the four lines: `cell` in each case;
- one kinked loop fewer: `states`.

## Scope

- The programs check numbers. The inequalities behind them are a written proof.
- **Review:** written by an AI and then re-derived by the same AI, at the owner's request, with a second program and the exact model. **No second reviewer, no owner read and no external review of Review 88 are recorded.** Reviews 82 and 85, on which it builds, had a second AI reviewer.
- Periodic cubic slices with even side only. No statement about other boundary conditions, about β > 13/20 or about the continuum.
- The continuum mass gap is OPEN.
