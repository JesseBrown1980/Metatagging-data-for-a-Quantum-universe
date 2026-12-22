# Strong-end rank 3: direct third elimination, β ≤ 1/3 (post-exploration replay)

Date: 2026-12-22. The integer-only checker [`ym4_rank3.py`](../ym4_rank3.py) is kept byte for byte as forwarded, SHA-256 `41d1e3ccf2779f2b046ae026d0625bcb8f5b3b6b155f114fcc4853fe7e15317e`. It builds on [R2](STRONG-END-RANK2.md) and the [Review 69 follow-up](STRONG-END-REVIEW69.md).

**Provenance.**
- The analysis (*YM4-third-decimation.pdf*, 12 pages) and the checker come from an outside AI research draft, forwarded by the user on 22 December.
- **The 1/3 trial came after a preliminary 0.330 test and after the rotation idea. The thresholds and margins were chosen after exploration.**
- This is a post-exploration replication, not a prospective prediction.
- The targets were frozen at `8f48ee1` before the import: [targets](STRONG-END-RANK3-REPLAY-TARGETS.md). CI checks that order.
- `check70.py` and the draft's archive were not received.

Labels follow `AGENT-DISCIPLINE.md`:
- **MEASURED:** checked in integers;
- **WRITTEN PROOF:** analysis checked by reading;
- **NAMED:** classical, cited;
- **OPEN.**

## What is new

1. **Four more links per 64 sites are integrated out**, one of the five maximum third cuts, and the comparison is redone for the marginal law.
2. **Haar rotation.**
   - Inside a hidden integral, the change of variable z′ = O_s z moves a companion link of the hidden triple into every other branch, and an intact link stays in its own branch.
   - Their mixed derivative is then a covariance bounded by 25Ct². This removes 5Ht² from each of 3600 occurrence pairs: 18 000 same-branch charges.
3. **A local operator.**
   - K = QP between the surviving link and its adjacent third hidden links contracts Lipschitz norms by δ_i = Σ_h c_ih·c_hi. Hence ‖K‖ ≤ δ_i on centred L².
   - The marginal Poincaré constant is E_i/(3(1 − δ_i)).
4. **Direct conditional integration.**
   - For direct factors that contain the new hidden link, the mixed derivative is averaged over that link before it is bounded.
   - This keeps cancellations in 948 contact costs per cell.
5. **Corrected tilt and oscillation bounds:** |ξ| ≤ 30T/(4 + 50T/13) < 19/25, and the omitted-factor oscillation is 50T/(4 + 32T/13).

## Verdicts against the frozen targets

| Target (`8f48ee1`) | Replay | Status |
|---|---|---|
| R1 normal and `-O` identical; 712 positive weights | identical; 712 | MEASURED_PASS |
| R2 census and packing as in Review 69 | as frozen | MEASURED_PASS |
| R3 3600 rotation pairs, 15 600 remaining, slots 8/28/240/672, supports 132/161 | as frozen | MEASURED_PASS |
| R4 unwrapped reconstruction, 0 mismatches | 182 rows × 27 classes × 5 cuts | MEASURED_PASS |
| R5 all five cuts below 0.998; designated-cut ceilings | 0.936668669, 0.943493206, 0.971156068, 0.994660854 | MEASURED_PASS |
| R6 B₀ intervals | 46.68, 51.97, 98.99, 521.33 | MEASURED_PASS |
| R7 ablation at 1/3 has minimum ratio > 1 | 1.0255, 1.0260, 1.0236 | MEASURED_PASS |
| R8 physical check | 11 392 + 256 links, 0 mismatches, at each endpoint | MEASURED_PASS |

Six mutations in [`tests/test_strong_end_rank3.py`](../tests/test_strong_end_rank3.py) are rejected for the expected reason:
- a tighter tilt ceiling;
- a smaller third mean;
- 522 → 521;
- 0.995 → 0.994;
- no rotation;
- no direct estimate.

Receipts: [output](STRONG-END-RANK3-RECEIPT.hbp) and [with 712 weights](STRONG-END-RANK3-WEIGHTS.hbp).

## What is checked and what is read

**MEASURED (exact):**
- the census, the cuts and their supports, unwrapped and on the torus;
- the rotation and contact counts;
- every endpoint scalar;
- the marginal matrices, rechecked on all physical links;
- the lift arithmetic;
- the ablations.

**WRITTEN PROOF:** pages 3–10 of the draft, together with R2 and the Review 69 follow-up.
- An AI reviewer (Claude) re-derived pages 3–10 and found no error.
- Untrusted floating-point checks agree:
  - the rotated mixed derivative reached at most 0.145 t², against 0.4025 t²;
  - the averaged direct derivatives reached at most 52–78% of the bounds.
- This is recorded as review 70 in the project notes.
- **No human or external review of this draft is recorded.**

**NAMED.** L. Wu, Ann. Probab. 34 (2006), Theorem 2.1.

## Consequences (conditional on the written proof)

On tori of side divisible by 8, the full heat bath with one rate-one clock per link has gap
- > 1/47 at β = 13/40;
- > 1/52 at 163/500;
- > 1/99 at 33/100;
- > 1/522 at 1/3.

These are stochastic dynamics gaps at fixed lattice spacing, **not the gap of the physical transfer matrix**.

## Scope

- At β = 1/3, 36T = 4, the closed boundary of the series bounds used. Going further needs new series bounds and a new comparison.
- OPEN: the transfer-matrix gap and the continuum mass gap.
