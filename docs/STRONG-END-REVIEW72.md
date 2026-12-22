# Strong-end Review 72: revised comparison to β ≤ 17/50, and a signed-time transfer bound (post-exploration replay)

Date: 2026-12-22. Four integer-only scripts are kept byte for byte as forwarded:
- [`ym4_range71.py`](../ym4_range71.py): the revised comparison;
- [`ym4_bridge72.py`](../ym4_bridge72.py): an independent orbit construction with no project imports;
- [`compare72.py`](../compare72.py) and [`spacetime72.py`](../spacetime72.py): cross-checks.

They build on [R3](STRONG-END-RANK3.md).

**Provenance.**
- The analysis (*YM4-comparison72.pdf*, 14 pages) and the scripts come from an outside AI research draft. The costs, endpoints and time weights were selected after exploration.
- The targets were frozen at `c37781d` before the import: [targets](STRONG-END-REVIEW72-REPLAY-TARGETS.md).
- **Human review: the user, Jesse Brown, reviewed the note on 22 December 2026 and agrees with it.**
- An AI reviewer (Claude) re-derived pages 3–13 and found no substantive error. That is review 72 in the project notes.
- There is no external peer review.

Labels:
- **MEASURED:** checked in integers;
- **WRITTEN PROOF:** analysis checked by reading;
- **NAMED:** classical, cited;
- **OPEN.**

## What changed from R3

1. **One normalization for six branches.**
   - The hidden-spin law λ is compared with its linear tilt through e^D ≥ 1 + D. This gives sup dλ/dν ≤ ρ = (1 − 25t²σ₀²/16)⁻¹, separately from the max/min ratio e*.
   - A companion link is costed as one rotation of the whole branch. That gives C, Cx and Cy for intact–intact, intact–companion and companion–companion pairs.
2. **Signed linear corrections.** Keeping the mixed third moment gives F = 1/4 − t/160 for the far score, and N_m with 0.35m² in place of m².
3. **A sharper density cost.** Jensen in the hidden spin gives sup dκ_i/dν ≤ Γ_i. For Lipschitz tests only the supremum is needed.
4. **Signed time.** Weighting each leg by z^{Δτ}, with M_z = A_z + B_zD_z, gives influences across n time steps of at most const·z⁻ⁿ.
5. **A transfer bound.** By Lüscher's positive transfer operator, ‖T|_{Ω⊥}‖ ≤ 1/z, so m_lat ≥ log z per time step, uniformly in the spatial volume.

## Verdicts against the frozen targets

| Target (`c37781d`) | Replay | Status |
|---|---|---|
| V1 normal and `-O` identical, weights receipts | identical | MEASURED_PASS |
| V2 designated-cut ceilings and lifts | 0.900252039 (< 32), 0.953833409 (< 65), 0.984782198 (< 192), **0.998257728 (< 1648)** | MEASURED_PASS |
| V3 controls at 17/50 above 1 | Γ_i → E_i: 1.0086; inherited direct terms: 1.0362 | MEASURED_PASS |
| V4 bridge: 24 row tests; rate floors | 2/3, 14/27, 2/7, 2/21 (revised); 18/29, 4/7, 2/5, 2/11 (PR #22 costs) | MEASURED_PASS |
| V5 `compare72.py` | 8 matrices, 253 472 entries, 1424 weights, 0 mismatches | MEASURED_PASS |
| V6 `spacetime72.py` | 182 272 physical time-weighted rows, 0 mismatches | MEASURED_PASS |

The orbit construction gives exactly the same peak fractions as both lattice checkers. Four mutations are rejected for the expected reason.

## Consequences (conditional on the written proof of R2, the Review 69 lift, R3 and this note)

| β | Full heat-bath gap | Lattice transfer bound m_lat ≥ log z |
|---|---|---|
| 13/40 | > 1/32 | log 2 > 2/3 |
| 1/3 | > 1/65 | log(17/10) > 14/27 |
| 169/500 | > 1/192 | log(4/3) > 2/7 |
| 17/50 | > 1/1648 | log(11/10) > 2/21 |

- These hold on spatial tori with sides divisible by 8 and infinite time, at fixed lattice spacing.
- The rate is uniform in the spatial volume.

## Known slip

Page 6 writes d₀ with 125t²/384; the correct coefficient is 150t²/384. With 150 the variance budget is 0.0051240 < 0.0052 at 17/50, so H and every matrix are unchanged.

## Scope

- At 17/50 only cut 3 passes, with a 0.17% margin.
- Nothing here controls β → ∞. **The continuum mass gap is OPEN.**
