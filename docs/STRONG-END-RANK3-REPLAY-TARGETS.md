# Rank 3 (direct third elimination, β ≤ 1/3): replication targets (frozen before import)

Date: 2026-12-22.

**Status: Post-exploration replication, not a prospective prediction.**

These targets are committed before `ym4_rank3.py` is in this repository. CI checks that order. Their values come from three places:
- the outside AI draft *YM4-third-decimation.pdf* (22 December 2026);
- the assertions built into the checker;
- one local replay, recorded as review 70 in the project notes.

## Provenance (from page 12 of the draft)

- The 1/3 trial came after a preliminary 0.330 test and after the rotation idea.
- The thresholds and decimal margins were chosen after exploration.
- There was no public preregistration.
- The draft claims no human or external review.
- `check70.py` and the replay archive the draft mentions were not received. Only `ym4_rank3.py` is imported.

## Checker bytes (as received)

| File | SHA-256 |
|---|---|
| `ym4_rank3.py` | `41d1e3ccf2779f2b046ae026d0625bcb8f5b3b6b155f114fcc4853fe7e15317e` |

## Targets

**R1. Replay.** The checker exits 0, and its normal and `-O` outputs are byte-identical. `--weights` prints 712 positive weights: 178 at each of 4 endpoints.

**R2. Census and packing**, the same as Review 69:
- 11 648 links;
- u_max = 19 602;
- five loads × 128;
- disjoint subsets numbering 1, 170, 1366, 614 and 5.

**R3. Rotation and direct contacts:**
- 3600 rotation pairs;
- 15 600 same-branch charges remaining;
- selected-cut contact slots 8, 28, 240 and 672;
- unwrapped supports 132, 161, 132 and 161.

**R4. Unwrapped reconstruction:** 182 rows, 27 count classes and 5 cuts, with 0 mismatches.

**R5. Comparison.** At β = 13/40, 163/500, 33/100 and 1/3:
- every one of the five maximum third cuts has a weighted maximum below 998/1000;
- the designated cut ((6,3,3), (7,3,2), (8,3,0), (9,3,3)) has ceilings 0.936668669, 0.943493206, 0.971156068 and 0.994660854;
- the largest individual cost is below 128/125.

**R6. Variance lift:** B₀ ∈ (46, 47), (51, 52), (98, 99) and (521, 522).

**R7. Ablation at 1/3.** Each of these matrices has minimum ratio above 1:
- the inherited rank-2 matrix (above 1.02);
- estimate (1) only;
- no rotation.

**R8. Physical check:** 11 392 survivors and 256 new hidden links at each endpoint, with 0 mismatches.

## Scope

- These are integer checks of finite inputs and of the arithmetic of a written argument. The analysis is not formalised.
- 36T = 4 at β = 1/3 is the closed boundary of the series bounds used.
- The heat-bath gaps are conditional, stochastic gaps at fixed lattice spacing, not the transfer-matrix gap.
- The continuum mass gap is OPEN.
