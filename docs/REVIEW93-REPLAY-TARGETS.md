# Review 93: replication targets and expected outputs (frozen before import)

Date: 2026-12-24.

**Status: Post-exploration replication, not a prospective prediction.**

This file and the two `.hbp` files in `review93/` are committed before any Review 93 program, test, workflow or note is in this repository. CI checks that order. The values come from project review 93 (written by an AI, Claude).

## Subject and class

**HOMOGENEOUS SU(2) Wilson action, four dimensions, 17/25 ≤ β ≤ 59/80, periodic cubic slices of even side ≥ 4, fixed lattice spacing.** It continues Reviews 82, 85, 88, 90 and 91. Class: **PROOF CANDIDATE**. The checked homogeneous endpoint in this repository stays at **β ≤ 17/50** (Review 72). It is not changed by this import.

## Bytes to be imported

| File | SHA-256 |
|---|---|
| `review93/reach93.py` | `bada1350389922020bfecfcaa5b1988b1651d7a68131ffe88181f88c08ec72e0` |
| `review93/recon93.py` | `09b59d6f8dbd9c427289c4e56c0e0009ce3e6b5e418dcc3281dd7ecb932d83f7` |

`reach93.py` differs from the file first sent to the owner in two ways. Its description named the wrong end of the range (147/200 instead of 59/80), and one helper is now defined in the file instead of being imported. The output is byte-identical.

They use programs that are already here:

| File | SHA-256 | Used by |
|---|---|---|
| `review82/half82.py` | `7b4750f1a0ef2ac806312c983690e0b820a1fec305c5a65d09fa6466059def2b` | `reach93.py` |
| `review85/reach85.py` | `1d9506765b86c583d94a24a1784a09e0c746d08158325ef326ebc6bc5b04448d` | `reach93.py` |
| `review88/reach88.py` | `7ccfb6a907e4824d901f9b87f3fd746ea0fb8db9ba24e14b871575896c3ea41b` | `reach93.py` |
| `review90/reach90.py` | `57f6eb8f49b3a84a1cc3bc57b2069fcc1cf6097bd5ee6d2f920d18a052f311d0` | `reach93.py` |
| `review91/reach91.py` | `5c5d1c4b057aeadc74d4cc2417d1dd719b88a2543b4f3d940af07c2f08376656` | `reach93.py` |
| `review82/recon82.py` | `5da1b3a7f1ec7af6287f9c2363c9f0b6502dfaf15b45b65b02ab9ccae49dc8b6` | `recon93.py` |
| `review85/recon85.py` | `9c398b7582f79a9891e86d7e28178c17e39e094debce50e4ab65bc00e3d1ce01` | `recon93.py` |
| `review88/recon88.py` | `b9ddd02fa96ce7a9a10468c6107a25159fa3f5e71f84be2a096a3b40e13d141d` | `recon93.py` |
| `review90/recon90.py` | `9ecc1919db91fba8056ab51ab64af95808df9d30067e3a607b05064b826f5f90` | `recon93.py` |
| `review91/recon91.py` | `254a90925269c3a4c9698b98c7d98fcb109fb92f725c920dd7302103ed70a747` | `recon93.py` |

The two chains share no code.

## Expected outputs

| Output | SHA-256 |
|---|---|
| `review93/reach93.hbp` | `1c42a8cc1bf8c6862756c6236840e45cecaa47a387acb2adbb1ee88bd99a183c` |
| `review93/recon93.hbp` | `ab477e36e81595e25a1705bc9d30c30b60e777a250cc84dbf50774479d138bed` |

## Targets

**P1 (box number).** e(2) ≤ 359/10000 on 39 cells covering [17/25, 73/100], and e(2) ≤ 408/10000 on 20 cells covering [73/100, 59/80]. Largest values of exp e(2) − 1: at most 35997/10⁶ and 41324/10⁶. Normal and `-O` outputs equal the receipt.

**P2 (gap).** On every slice (2n)³, n ≥ 2: λ₁ ≤ (835/1000)·λ₀ for 17/25 ≤ β ≤ 73/100, after 63 single rounds; λ₁ ≤ (91/100)·λ₀ for 73/100 ≤ β ≤ 59/80, after 124 single rounds.

**P3 (separate reconstruction).** `recon93.py` gives at most 36483709/10⁹ and 41490123/10⁹ on 29 + 17 other cells, and the same numbers of rounds. It finds the states of energy 6 from the cycle space of the link graph. Their number, 3364, equals the count of `recon82.py`.

**P4 (Lemma E in an exact model).** Z₂ gauge theory on the slice, every centre twist: at activities 1/20, 4/25 and 1/4 with 1 to 3 open directions, and at 4/25 with none, the remainder is positive and lies below the bound of Lemma E. The ratio bound/exact is below 1.09 at activities up to 4/25 and below 1.26 at 1/4.

**N1 (negative controls).** Each change is rejected for the stated reason:
- the old remainders, or claiming 320/10000: `cell`;
- leaving out the start of the interval: `cover`;
- one state of energy 6 missing: `neutral, energy 6`;
- one kind of state with wrong labels in the reconstruction: `the lists of states of energy 6 agree`.

## Scope

- The programs check numbers. The inequalities behind them are a written proof.
- **Review:** written by an AI and checked by the same AI. The owner reports that he reviewed it himself on 24 December 2026 ("Human jesse. Good"). No second reviewer of the lemmas and no external review are recorded. The reading of Reviews 88 to 90 by a friend of the owner does not cover it.
- Periodic cubic slices with even side only, β ≤ 59/80, fixed spacing.
- The continuum mass gap is OPEN.
