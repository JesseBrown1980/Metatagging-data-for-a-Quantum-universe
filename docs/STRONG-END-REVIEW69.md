# Strong-end Review 69 follow-up: individual costs, a conditional-variance lift, β ≤ 163/500 (post-exploration replay)

Date: 2026-12-22. Three integer-only checkers are kept byte for byte as forwarded:
- [`ym4_followup69.py`](../ym4_followup69.py), SHA-256 `10cea682…`;
- [`ym4_projection_lift.py`](../ym4_projection_lift.py), SHA-256 `f31d5e2a…`;
- [`check69.py`](../check69.py), SHA-256 `a4af9476…`.

They build on the rank-2 checker [`ym4_rank2.py`](../ym4_rank2.py) ([R2](STRONG-END-RANK2.md)).

**Provenance.**
- The analysis (*YM4-review68-followup.pdf*, 11 pages) and the checkers come from an outside AI research draft, forwarded by the user on 22 December.
- **The following were chosen after exploration:**
  - the individual-row costs;
  - the endpoints 13/40 and 163/500;
  - the tail level 1/169.
- This is a post-exploration replication, not a prospective prediction.
- The targets were frozen at `5e22279` before any of these checkers was imported: [targets](STRONG-END-REVIEW69-REPLAY-TARGETS.md). CI checks that order.

Labels follow `AGENT-DISCIPLINE.md`:
- **MEASURED:** checked in integers;
- **WRITTEN PROOF:** analysis checked by reading;
- **NAMED:** classical, cited;
- **OPEN.**

## What is new

1. **Individual density costs.** The influence on link i depends only on its own conditional law κ_i. So each row of the R2 comparison can carry its own cost E_i = (1 − ω_i)^{-1}, in place of the uniform 511/500.
   - At 13/40 the weighted maximum falls from 0.99696 to 0.991024.
   - At 163/500 it is 0.998187 with individual costs. The uniform-cost matrix is obstructed there: its minimum ratio is 1.00397 > 1.
2. **A conditional-variance lift.**
   - Suppose (1) a two-block bound holds: Var(E[h(H)|X]) ≤ A·E Var(h(H)|X).
   - Then ‖Pf‖ ≤ √(1+A)‖(I−Q)f‖ + √A‖(I−P)f‖.
   - Summing over retained links gives B_full ≤ 1 + B(1 + a + b).
   - This replaces R2's exponential star costs e^{27T} and e^{12β}.
3. **Third cut, a negative result.** Five maximum third cuts exist, each with four links per 64 sites. But with the existing nonnegative costs, a contracting vector for the substituted matrix exists exactly when one exists for the original. So that substitution cannot extend the interval.
4. **Single-link curvature.** P(Ric + Hess_ii < 0 | other links) < 1/169 at every β ≥ 0. This covers single links only.

## Verdicts against the frozen targets

| Target (`5e22279`) | Replay | Status |
|---|---|---|
| T1 normal and `-O` outputs identical | all three checkers | MEASURED_PASS |
| T2 `--base` verifies the rank-2 checker and both receipts | both checkers | MEASURED_PASS |
| T3 census: 11 648 links, u_max = 19 602, five loads × 128 | as frozen | MEASURED_PASS |
| T4 packing: 1, 170, 1366, 614, 5; leading pairs 586, 585, 584, 586, 585 | as frozen | MEASURED_PASS |
| T5 13/40: R2 q reproduced; individual max < 0.992 | 0.991023850 (ceiling) | MEASURED_PASS |
| T6 163/500: uniform min > 1; individual max < 0.999; cost < 511/500 | 1.00397; 0.998186767 (ceiling); 1.021819 | MEASURED_PASS |
| T7 feedback: all five cuts pass with individual costs, fail with uniform at 163/500 | as frozen | MEASURED_PASS |
| T8 lift: B₀ < 803 (R2 q), ∈ (273, 274), ∈ (1350, 1351) | 802.84, 273.86, 1350.9 | MEASURED_PASS |
| T9 tilt range fails at 327/1000 | rejected | MEASURED_PASS |
| T10 tail 1/169 holds, 1/180 fails the sufficient condition | as frozen | MEASURED_PASS |
| T11 projection lift: < 1500; < 402 and < 814; < 803 and not < 802; binary 32 000 / 0 | 1458.4; 401.9, 813.4; 802.84 | MEASURED_PASS |
| T12 `check69.py`: replays, 182-row cross-check, six mutations | peaks match the receipts | MEASURED_PASS |

Five more mutations in [`tests/test_strong_end_review69.py`](../tests/test_strong_end_review69.py) are also rejected for the expected reason:
- tightening 274 to 273;
- tightening the 0.992 row target to 0.991;
- disabling the 0.327 tilt control;
- tightening 803 to 802;
- a coarser first-lift multiplier.

Receipts:
- [follow-up](STRONG-END-REVIEW69-FOLLOWUP.hbp);
- [with the 364 weights](STRONG-END-REVIEW69-FOLLOWUP-WEIGHTS.hbp);
- [projection lift](STRONG-END-REVIEW69-PROJECTION-LIFT.hbp).

## What is checked and what is read

**MEASURED (exact):**
- the census, the packing and the cut supports, unwrapped and on the torus;
- every endpoint scalar inequality;
- the individual-cost matrices, rechecked on all 11 648 physical links;
- the feedback matrices;
- the lift arithmetic;
- the curvature polynomial;
- 32 000 binary two-block cases.

**WRITTEN PROOF:**
- the individual-cost comparison (pages 2–3);
- the two-block inequality and its use (pages 4–6);
- the third-cut equivalence (page 8);
- the curvature tail and energy bound (pages 9–10);
- everything R2 already depends on.

Review so far:
- **An AI reviewer (Claude) re-derived pages 2–10** and found no error.
  - Untrusted floating-point checks agree: the two-block inequality held in 60 000 random finite cases and is sharp, and the true single-link tail peaks near 1/258.
  - This is recorded as review 69 in the project notes.
- **No human or external review of this follow-up is recorded.** The user's own read covered R2.

**NAMED.** L. Wu, Ann. Probab. 34 (2006), Theorem 2.1: λ₁ ≥ 1 − r_sp(C) for L = Σ_i(μ_i − I).

## Consequences (conditional on the written proof)

On tori of side divisible by 8, the full heat bath with one rate-one clock per link has:
- gap > 1/1351 at β = 163/500;
- gap > 1/274 at β = 13/40.

These are stochastic dynamics gaps at fixed lattice spacing, **not the gap of the physical transfer matrix**.

## Scope

The analysis is not formalised. The tilt range is nearly exhausted at 163/500: 15T/2 = 0.79707 against 0.8.

OPEN:
- a direct bound on the third-cut factors;
- mixed-link curvature;
- the transfer-matrix gap;
- the continuum mass gap.
