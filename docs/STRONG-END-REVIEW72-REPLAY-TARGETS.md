# Review 72 (revised comparison, β ≤ 17/50, signed-time transfer bound): replication targets (frozen before import)

Date: 2026-12-22.

**Status: Post-exploration replication, not a prospective prediction.**

These targets are committed before any of the four scripts below is in this repository. CI checks that order. Their values come from three places:
- the outside AI draft *YM4-comparison72.pdf* (22 December 2026);
- the assertions built into the scripts;
- one local replay, recorded as review 72 in the project notes.

## Provenance

- The revised comparison, the endpoints and the time weights z were selected after exploration (page 1 of the draft).
- There was no public preregistration.
- Human review: the user, Jesse Brown, reviewed the note on 22 December 2026 (15:28 local) and agrees with it. There is no external peer review.
- One constant slip was found in review: page 6 uses d₀ with 125t²/384 where 150t²/384 is correct. With 150 the variance budget is 0.0051240 < 0.0052 at 17/50, so nothing changes.
- `replay.sh` and the draft's archive were not received. `compare72.py` and `spacetime72.py` import `pr22`, the PR #22 checker; tests supply it as a copy of `ym4_rank3.py`.

## Script bytes (as received)

| File | SHA-256 |
|---|---|
| `ym4_range71.py` | `4548a5eaa7defed56a8ff78d1eb249b3f53aa6d0bcb341af5f483b72b63e0389` |
| `ym4_bridge72.py` | `08b8e3da7d4536ccee6f72e74f2c369936d155910638977909cdd7ea600009d9` |
| `compare72.py` | `c6d693b7dcf91720d292942a79a320c989bf78d9115b0ac2269bd46b10cced22` |
| `spacetime72.py` | `1966448f3e6d2e69748fb46e87eede563a1c0ba0c8439ccf960a2017c048f7f0` |
| `ym4_rank3.py`, imported as `pr22` | `41d1e3ccf2779f2b046ae026d0625bcb8f5b3b6b155f114fcc4853fe7e15317e` |

## Targets

**V1. Replay.**
- `ym4_range71.py` and `ym4_bridge72.py` exit 0, and their normal and `-O` outputs are byte-identical.
- Output SHA-256: `1bb4490d…` (range) and `de44ab51…` (bridge).

**V2. Revised comparison, designated cut 3:**

| β | Ceiling | Full inverse gap |
|---|---|---|
| 13/40 | 0.900252039 | < 32 |
| 1/3 | 0.953833409 | < 65 |
| 169/500 | 0.984782198 | < 192 |
| 17/50 | 0.998257728 | < 1648 |

At 17/50, cuts 1, 2, 4 and 5 have minimum ratio above 1.

**V3. Controls at 17/50.** Each has minimum ratio above 1:
- E_i in place of Γ_i: 1.008642917;
- the inherited direct terms: 1.036171560.

**V4. `ym4_bridge72.py`:**
- 24 row tests: the PR #22 ceilings at four endpoints, the revised ceilings at four endpoints, and q(z) < 1 for both z and 1/z.
- Time weights z: 19/10, 9/5, 3/2 and 6/5 (PR #22 costs); 2, 17/10, 4/3 and 11/10 (revised costs).
- Rate floors 2(z−1)/(z+1): 18/29, 4/7, 2/5 and 2/11; then 2/3, 14/27, 2/7 and 2/21.
- Controls with minimum ratio above 1: E_i, inherited, z = 9/8, and unsigned legs.

**V5. `compare72.py`:** 8 matrices, 253 472 entries, 1424 weights, 0 mismatches.

**V6. `spacetime72.py`:** 16 tests and 182 272 physical time-weighted rows, with 0 mismatches.

## Scope

- These are integer checks of finite inputs and of the arithmetic of a written argument. Nothing is formalised.
- The heat-bath gaps and the transfer bound m_lat ≥ log z are conditional on the written analysis. They hold at fixed lattice spacing, on spatial tori with sides divisible by 8.
- The continuum mass gap is OPEN.
