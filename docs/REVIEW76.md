# Review 76: two more special periodic models, and one shared wall

Date: 2026-12-23. Source: the outside AI's draft [YM4-walls76.pdf](YM4-walls76.pdf) and its programs, byte for byte in [`review76/`](../review76/). Expected outputs were frozen at `501e2cc` before the import ([targets](REVIEW76-REPLAY-TARGETS.md)). **Post-exploration replication, not a prospective prediction.**

**The homogeneous volume-uniform record is unchanged: β ≤ 17/50 (Review 72).**

## Part 1. SPECIAL PERIODIC MODELS A and B (not homogeneous Yang–Mills)

Both keep every strong plaquette of the [Review 75 model](REVIEW75.md) and make some 3⁴ blocks completely strong.

| Per 6⁴ period (7,776 plaquettes) | Review 75 | Model A | Model B |
|---|---|---|---|
| Plaquettes at β = 5/2 | 3,936 | 4,096 | 4,256 |
| Coupling on the rest | 1/5000 | 1/1600 | 1/3500 |
| Closed unit cubes, of 5,184 | 0 | 192 | 384 |
| Closed unit 4-cubes, of 1,296 | 0 | 32 | 64 |
| Largest row, time weight 3/2 on any axis | 0.984101 | 0.955523 | 0.970505 |
| Physical rows rebuilt, mismatches | 147,258, 0 | 433,440, 0 | 401,472, 0 |

| Statement | Evidence | Status |
|---|---|---|
| Row bounds above, nine positive integer vectors per model | `cells76.py`, `physical76.py` | MEASURED_PASS |
| Closed-cell counts | independent count in `tests/test_review76.py` | MEASURED_PASS |
| **Averaging rule.** A hidden variable that occurs exactly once in a weak plaquette word contributes a factor κ₁ < 317/625. The direct cost of that plaquette drops from γ to γ·min(1, (317/625)^s + γN) | pages 7–8; removing it makes both comparisons fail (negative control) | WRITTEN PROOF, AI-audited |
| Transfer bound m ≥ log(3/2)/3 > 2/15 per fine step, uniform in spatial volume (sides multiples of six, at least twelve), at fixed spacing | pages 5–10, on top of the integer rows | WRITTEN PROOF, AI-audited |

**These bounds are about models A and B only.** Raising the weak couplings to 5/2 would give the homogeneous theory. Nothing here justifies that step.

## Part 2. LOCAL DIAGNOSTIC: one wall between two 3×3 panels

All 27 interior links are integrated exactly by characters, for a prescribed exterior. The contrast is |tanh(D/4)| for an antipodal change of two boundary links on opposite sides of the wall.

| Exterior, every coupling 5/2 | Middle links | Junction links |
|---|---|---|
| Cancelling | 0.0000197 | 0.0000197 |
| Aligned path | 0.102737 | 0.518768 |
| Aligned path, change in a sign event (total-variation lower bound) | 0.043642 | 0.232313 |

Values are rounded down (`wall76.py`, MEASURED_PASS; derivation WRITTEN PROOF, AI-audited). So a bound that holds for every exterior must pay for the aligned one. The table does not bound the contrast over all exteriors, and it says nothing about how likely the aligned exterior is.

## Replay

```
python3 -B -m unittest tests.test_review76 -v
```

About 80 seconds: normal and `-O` outputs, the closed-cell count, and four negative controls. The 2.1 MB weight table is regenerated and compared by hash instead of being stored.

## Review status

AI-audited (project review 76). No owner read of Review 76 is recorded. No external review.

**The homogeneous theory at β = 5/2 and the continuum mass gap are OPEN.**
