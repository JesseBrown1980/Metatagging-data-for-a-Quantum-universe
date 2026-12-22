# Review 69 follow-up: replication targets (frozen before import)

Date: 2026-12-22.

**Status: Post-exploration replication, not a prospective prediction.**

These targets are committed before any of the three checkers is in this repository. CI checks that order. Their values come from three places:
- the outside AI draft *YM4-review68-followup.pdf* (22 December 2026);
- the assertions built into the checkers;
- one local replay of `ym4_followup69.py`, recorded as review 69 in the project notes.

The two other checkers had not been run here when these targets were written.

## Provenance (from page 11 of the draft)

- The following came out of exploration:
  - the individual-row density costs;
  - the endpoints 13/40 and 163/500;
  - the sufficient tail level 1/169.
- The 163/500 trial was recorded before the third-cut search.
- There was no public preregistration.
- The draft claims no human or external review.

## Checker bytes (as received)

| File | SHA-256 |
|---|---|
| `ym4_followup69.py` | `10cea6828d6982ffde62ae735d33d1efea51c2ce7cc6305ee153e00f25145bd6` |
| `ym4_projection_lift.py` | `f31d5e2a9734c01479241e8ddec8a28b8dbcafc200259e28364472eeac68454d` |
| `check69.py` | `a4af94765c0510aff6808f99eb8d07c5af6cb0b41ec8c26bd3ec0745cd75d35a` |
| `ym4_rank2.py` (already imported at `01a82f5`) | `8d493539b858d43a3a55765fd1e81943629e8304c16ffdde114391a8caaf127a` |

## Targets

**T1. Replay.** Each checker exits 0, and its normal and `-O` outputs are byte-identical.

**T2. `ym4_followup69.py --base`** verifies the original rank-2 checker and both of its receipts, normally and under `-O`.

**T3. Census on the 8⁴ period:**
- 11 648 surviving links;
- largest score row u_i = 19 602;
- the five group loads 394 911, 426 984, 440 908, 481 584 and 513 903, each 128 times.

**T4. Third-cut packing:**
- 14 resource classes and 170 eligible types;
- disjoint subsets of size 0–4 number 1, 170, 1366, 614 and 5, with none of size 5;
- the five maximum cuts keep 586, 585, 584, 586 and 585 leading pairs, out of 660.

**T5. Comparison at β = 13/40:**
- With the uniform cost 511/500, the 14-step vector reproduces R2's 209615401896832063715997/210254477561000000000000 exactly.
- With individual costs, the weighted maximum is below 992/1000, with a ceiling of 0.991023850.

**T6. Comparison at β = 163/500:**
- With the uniform cost, the minimum ratio exceeds 1. That is an obstruction for that matrix.
- With individual costs, the weighted maximum is below 999/1000, with a ceiling of 0.998186767.
- The largest individual cost is below 511/500.

**T7. Third-cut feedback:**
- with individual costs, every one of the five cuts passes at both endpoints;
- with the uniform cost at 163/500, every one fails.

**T8. Variance lift:**
- B₀ < 803 with R2's q;
- B₀ ∈ (273, 274) at 13/40 with individual costs;
- B₀ ∈ (1350, 1351) at 163/500.

**T9. Endpoint control:** the tilt range fails at β = 327/1000.

**T10. Single-link curvature:**
- the polynomial sufficient condition holds for the tail level 1/169;
- it fails for 1/180, which serves as a control.

**T11. `ym4_projection_lift.py`:**
- COARSE: inverse < 1500;
- LOCAL: first inverse < 402 and full inverse < 814;
- PRECISE: full inverse < 803, and not < 802;
- BINARY: 256 tables and 32 000 tests with no violation, while the zero-correlation mutation fails at least once.

**T12. `check69.py`:**
- it replays all three outputs in both modes;
- it recomputes the 182 individual-cost rows from the unchanged rank-2 counter and the saved weights, landing on the published peaks 0.991023850 and 0.998186767;
- six mutations of `ym4_followup69.py` fail at the named checks.

## Scope

- These are integer checks of finite inputs and of the arithmetic in a written argument. The analysis is not formalised.
- The heat-bath gaps are conditional on the written proof. They are stochastic dynamics gaps, not the physical transfer-matrix gap.
- The continuum mass gap is OPEN.
