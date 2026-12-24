# Review 91: the transfer gap for 13/20 ≤ β ≤ 17/25 (proof candidate, continues Reviews 82, 85, 88 and 90)

Date: 2026-12-24. Programs in [`review91/`](../review91/). Expected outputs were frozen at `7fe1f60` before the import ([targets](REVIEW91-REPLAY-TARGETS.md)). **Post-exploration replication, not a prospective prediction.** Read [Review 82](REVIEW82.md), [Review 85](REVIEW85.md), [Review 88](REVIEW88.md) and [Review 90](REVIEW90.md) first.

| Part | Evidence | Status |
|---|---|---|
| Box number on [13/20, 17/25] and the rounds up to all even sides | `reach91.py`, integers only | MEASURED_PASS |
| The same numbers from separate code; states of the open slices enumerated | `recon91.py`, integers only | MEASURED_PASS |
| The new lemma and the bounds of its remainders in an exactly solvable model | `tests/test_review91.py` | MEASURED_PASS |
| The inequalities behind the numbers (sections 3 and 4) | written proof below | WRITTEN PROOF by one AI, checked by the same AI; no second reviewer |

**Class: PROOF CANDIDATE. The checked homogeneous endpoint of this repository stays at β ≤ 17/50 (Review 72).**

## 1. Statement

SU(2) lattice gauge theory in four dimensions, Wilson weight exp(β·½Tr U) per plaquette, periodic lattices, fixed spacing. λ₀ > λ₁ ≥ … ≥ 0 are the eigenvalues of the one-step transfer matrix on all gauge-invariant functions of the slice L³, winding sectors included. L is even and at least 4.

| Range | Box number | Result | Gap per step |
|---|---|---|---|
| 13/20 ≤ β ≤ 27/40 | e(2) ≤ 359/10000 | **λ₁ ≤ 0.835·λ₀** (Review 90 has 0.91 up to 33/50) | ≥ 0.18 |
| 27/40 ≤ β ≤ 17/25 | e(2) ≤ 408/10000 | **λ₁ ≤ 0.91·λ₀** (new range) | ≥ 0.094 |

With Reviews 82, 85, 88 and 90 this covers 0 < β ≤ 17/25 = 0.68. Only one ingredient changes: the flux-free weight 1 + x of the torus 2⁴.

**A plan corrected.** Review 90 named the weight with two charges as the next target. A measurement showed that this is worth only about 0.002 in β. The largest waste is in x: it enters e(2) about sixteen times.

**Not claimed:** other boundary conditions, odd sides, non-cubic slices, uniqueness of the infinite-volume state, β > 17/25, or the continuum.

## 2. The waste

Review 88 bounds the constant state against all states with E ≥ 6 by 2u⁶(M − 1), with M ≥ E F² ≈ 16 to 23. That treats the whole weight F² as if it sat on states with E = 6. In truth almost none of it does.

## 3. Peeling

Let A_j be the flux-free weight of the lattice with all sides 2 in which j directions are open (two sites, one link) and 4 − j are periodic. So A₀ = 1 + x, and A₄ is the open hypercube. For j ≤ 3 let F_j be the weight on the three-dimensional slice with j open directions.

**Lemma D.** For j = 0, …, 3

 A_j = 2A_{j+1} − ⟨(E F_j)²⟩ + R_j,

where ⟨·⟩ is the average over the centre twists of the slice and R_j is the average of Σκₛκₜ|⟨s|F_j|t⟩|² over neutral states s, t that are both different from the constant. Hence

 1 + x = 16A₄ − 8⟨(E F₃)²⟩ − 4⟨(E F₂)²⟩ − 2⟨(E F₁)²⟩ − ⟨(E F₀)²⟩ + R₀ + 2R₁ + 4R₂ + 8R₃.

*Proof.* Read a periodic direction as time. A_j is the average over the slice twists of Tr₀((F_jK)²) = Σκₛκₜ|⟨s|F_j|t⟩|². The pairs with s or t constant give 2Σₛκₛ⟨1|F_j|s⟩² − (E F_j)² = 2⟨1|F_jKF_j|1⟩ − (E F_j)². The average of ⟨1|F_jKF_j|1⟩ is the weight with the time direction open, that is A_{j+1}. Twists in planes with an open direction can be removed by a change of variables, so the averages match. ∎

All sums over high states against the constant have disappeared. What remains:

- **A₄ from above.** A₄ = Σκₛ⟨1|F₃|s⟩² ≤ C² + 6u⁴C₁² + u⁶(E F₃² − C² − 6C₁²). C and C₁ are the open cube without and with χ₁ on one face. All three are exact character sums. The open cube has only its six faces as states with E = 4.
- **⟨(E F_j)²⟩ from below** by B_j², with B₃ = C, B₂ = Tr W² (W_{ik} = aᵢ⁴⟨χᵢ|f|χ_k⟩, exact), B₁ = 1 + 4u⁴(2a₁)² and B₀ = 1 + 8u⁴(2a₁)².
- **R_j from above** by u⁸·Block_j + min(2u⁶M_jk_j, 2n_ju¹⁰M_j + u⁶M_jk_j), as in Review 88.

Leading order: 16·8 − 8·2 − 4·4 − 2·8 − 16 = 64 cubes, the right number for 2⁴.

## 4. The remainders

**Block_j.** There are 54, 36, 20 and 6 neutral states with E = 4 for j = 0, 1, 2, 3. The bounds of Review 88 for single matrix elements stay valid on the slices with open directions:

- If the time direction d of Lemma A is periodic, the terms are the same. The two-dimensional sums m, N, L have nonnegative terms. Opening a direction replaces the coefficients of the removed plaquettes by those of the constant 1, which makes every term smaller or equal. The number k refers to fewer states.
- If d is open, there is one kernel between the two layers instead of two. The matrix element is ⟨1|F₂g₀K′F₂g₁|1⟩. Its bound consists of the main term and one of the terms already present.

**M_j ≥ E F_j².** For j = 0 as in Review 88. For j = 1: 16 plaquettes, (E₀+E₁)² + u⁴Q₂ + u⁶(ef₂ − 1), all at coupling 2β. For j = 2: 10 plaquettes, Tr W² at 2β. For j = 3: the open cube at 2β. Each time multiplied by the power of z(2β)/z(β)² that belongs to the number of plaquettes.

**k_j.** Lemma B with j open directions:

 1 + k_j = [Σ_{D ⊂ periodic} H(j,|D|)^{4/3}]/(2^{3−j}·z(β)^{24−4j}), H(a,b) = E z(β|g₁+…+g_a+2(g′₁+…+g′_b)|)³.

An open direction joins a site to its neighbour by one link, so it contributes one unit vector and no centre sign. The rest of the proof is unchanged.

At β = 17/25, R₀ … R₃ are at most 7.4·10⁻⁴, 1.5·10⁻⁴, 4.0·10⁻⁵ and 8·10⁻⁶.

## 5. Result

`reach91.py` evaluates everything with integers on 15 cells. Largest exp e(2) − 1: 0.036431 for β ≤ 27/40 (allowed 0.036552) and 0.041590 for β ≤ 17/25 (allowed 0.041643). The cells are narrow because large terms of both signs cancel in Lemma D. The rounds of Review 82 run to n = 63 in the first case and n = 124 in the second. ∎

`recon91.py` recomputes the numbers with separate code on 15 other cells. It finds the states, plaquettes and links of the partly open slices by enumeration and gets the walk moments from a different recursion. At β = 17/25 it gives x ≤ 0.006860; `reach91.py` gives 0.006873 on its last cell.

| At β = 13/20 | Review 90 | Now | Sampled |
|---|---|---|---|
| x | 0.00561 | 0.00498 | 0.00433 ± 0.00012 |

## 6. Checks

- **Exactly solvable model** (Z₂ gauge theory, activities 1/20, 4/25 and 1/4, integers only). The weight with the time direction open equals the weight of the next level, exactly, at every level. Each remainder R_j is ≥ 0 and lies below its bound.
- **Matrix elements on the partly open slices**, Z₂, exact, all twists: 24,579 comparisons with the bound of the closed slice, none above it (exploration, not part of the hosted test).
- **Sampling** (support only): H(a,b) for four pairs within 0.3 % and below the program's upper bounds; x at β = 13/20 as in the table above.

## 7. What limits the range now

The remainders R_j still make up most of the excess of x, and most of R₀ comes from pairs in which one state has E ≥ 6. Replacing the supremum of |s|² there by its mean with the weight F² should help. So should the same treatment of the weights with one charge. An estimate, not a proof: together they reach about β = 0.70. The route through lattices of side 2 ends near 0.9 even with perfect weights (measured). *Corrected on 24 December 2026: this sentence used to say that the box of side 2 itself ends there. The box number e(2) stays below its threshold up to about β = 1.3 (measured).*

## 8. Replay

```
python3 -B -m unittest tests.test_review91 -v
PYTHONPATH=review82:review85:review88:review90 python3 -B review91/reach91.py
```

The test takes about four minutes: normal and `-O` outputs, the frozen values, the exact model and six negative controls.

## 9. Review status

- Written by an AI (Claude) and checked by the same AI. **No second AI reviewer, no owner read, no reading by others and no external review of Review 91 are recorded.** It builds on Reviews 88 and 90, which have no second AI reviewer either.
- Where a reader should push: in Lemma D, that the averages over twists match from one level to the next; in section 4, that the bounds of the closed slice stay valid on the partly open ones.
- **The continuum mass gap is OPEN, and this result does not bear on it.**
