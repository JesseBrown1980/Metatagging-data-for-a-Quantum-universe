# Review 72 corrected edition (page 6, coefficient 150): replication targets (frozen before import)

Date: 2026-12-22.

**Status: Post-exploration replication, not a prospective prediction.**

These targets are committed before `verify_page6.py`, `ym4_range72_corrected.py`, the corrected receipts, `replay.sh` and the corrected PDF are in this repository. CI checks that order. The values come from three sources:
- the outside AI's corrected edition, *YM4-comparison72-corrected.pdf* (22 December 2026);
- the assertions built into the two scripts;
- one local replay, recorded as review 73 in the project notes.

## Provenance

- Review 72 (merged in PR #23) found one slip on page 6 of the first edition. The remainder coefficient was written as 125t²/384, but it should be 150t²/384, because |P₀ + w| ≤ B + 1 = 6 and 5²·6 = 150.
- The outside AI then issued a corrected edition. Only these parts changed:
  - the status paragraph on page 1;
  - page 6;
  - the record on page 14;
  - the page footers.

  The matrices, weights and transfer argument are unchanged.
- `replay.sh` came without its archive, so the checksum file, the receipts and its copy of `ym4_range72_corrected.py` were not received.
  - `ym4_range72_corrected.py` is rebuilt here exactly as `replay.sh` defines it: `ym4_range71.py` with its single occurrence of `125*sq(t)*R(1,384)` replaced by `150*sq(t)*R(1,384)`.
  - `replay.sh` is kept byte for byte, as a record only. The test carries out its steps.
- Human review: Jesse Brown read the Review 72 note on 22 December 2026 and agrees with it. There is no external peer review.

## Bytes

| File | SHA-256 |
|---|---|
| `verify_page6.py` (as received) | `00b22d3befb466580cb6874f4ab21e1237ddc6e4e7b9eff4d29a4346abde53a8` |
| `ym4_range72_corrected.py` (rebuilt as above) | `404a627af1a88c32195ba8eb2225ec75898d189459b7ef88b5178194d9fb5f1a` |
| `replay.sh` (as received; kept as `docs/STRONG-END-REVIEW72-CORRECTED-REPLAY.sh`) | `94f3fd5818cd6a12e60d0c8317a8635e1d3d1ba89708c0def13da8778dc89494` |
| `YM4-comparison72-corrected.pdf` (as received; kept in `docs/`) | `2c612e9437609387735e0f0bb6d36121bb5e9e01541e0052880d574f9dd17b54` |
| `ym4_range71.py` (already here since PR #23) | `4548a5eaa7defed56a8ff78d1eb249b3f53aa6d0bcb341af5f483b72b63e0389` |

## Targets

**C1. `verify_page6.py`**
- It exits 0, and its normal and `-O` outputs are byte-identical, with SHA-256 `9867939727b3827020c291410c8ce34daab0c1ee6ca503563922b070ee71682d`.
- It prints four `PAGE6` lines with `coefficient=150`:

| β | `ceil_1e7` | `ceil_1e12` |
|---|---|---|
| 13/40 | 46712 | 4671184828 |
| 1/3 | 49174 | 4917386499 |
| 169/500 | 50611 | 5061083679 |
| 17/50 | 51240 | 5123980448 |

- Every budget is below the cap 13/2500.
- The last line is `PASS|endpoints=4|inflated_300=REJECT|integer_arithmetic=YES`.

**C2. Derived file.** `ym4_range72_corrected.py` equals `ym4_range71.py` with exactly one substitution: `125*sq(t)*R(1,384)` → `150*sq(t)*R(1,384)`.

**C3. Corrected receipts.**
- `ym4_range72_corrected.py` and `ym4_range72_corrected.py --weights` exit 0, and their normal and `-O` outputs are byte-identical.
- Each output equals the Review 72 receipt (`STRONG-END-REVIEW72-RANGE.hbp`, `STRONG-END-REVIEW72-RANGE-WEIGHTS.hbp`) with exactly four replacements: `|delta_var_ceil=4524|` → `4672`, `4754` → `4918`, `4888` → `5062`, `4947` → `5124`.
- Output SHA-256: `24bdfc8f86a7d4d40d5c4143c101ec8854a72df0e44a620108d2ca9df4e92f8c` (main) and `1fc1914148f96efef0c17825832ae7972b133432901fac68551daef591bb00d5` (weights).
- All cut ceilings, lifts, witnesses and controls are unchanged, including 0.998257728 and < 1648 at 17/50.

**C4. Two computations agree.** At each endpoint, the variance ceiling in C3 equals `verify_page6.py`'s `ceil_1e7` divided by 10 and rounded up: 4672, 4918, 5062, 5124.

**C5. Controls**, each failing with the stated reason:
- `verify_page6.py` with `coefficient = 5*5*(1+4)`: `ArithmeticError: Taylor bound at B=5`.
- `ym4_range72_corrected.py` with `DG=R(51,10000)`: `ValueError: variance budget`. The 17/50 budget is 0.0051240 > 0.0051. The uncorrected `ym4_range71.py` with the same change still passes (0.004947), so this control separates 125 from 150.

## Scope

- These are integer checks of one constant in a written argument. Nothing is formalised.
- The heat-bath gaps and the transfer bound m_lat ≥ log z remain conditional on the written analysis, at fixed lattice spacing.
- The continuum mass gap is OPEN.
