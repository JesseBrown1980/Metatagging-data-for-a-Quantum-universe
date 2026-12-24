# Review 85: the transfer gap for 1/2 ≤ β ≤ 57/100 (proof candidate, continues Review 82)

Date: 2026-12-23. Programs in [`review85/`](../review85/). Expected outputs were frozen at `31cbd1f` before the import ([targets](REVIEW85-REPLAY-TARGETS.md)). **Post-exploration replication, not a prospective prediction.** Read [Review 82](REVIEW82.md) first.

| Part | Evidence | Status |
|---|---|---|
| Box number on [1/2, 57/100] and the rounds up to all even sides | `reach85.py`, integers only | MEASURED_PASS |
| The same numbers from separate code; census per charge | `recon85.py`, integers only | MEASURED_PASS |
| The three new steps in an exactly solvable model | `tests/test_review85.py` | MEASURED_PASS |
| The inequalities behind the numbers (sections 2 to 4) | written proof below | WRITTEN PROOF, by one AI, re-derived by a second AI reviewer; read by the repository owner |

**Class: PROOF CANDIDATE. The checked homogeneous endpoint of this repository stays at β ≤ 17/50 (Review 72).**

## 1. Statement

SU(2) lattice gauge theory in four dimensions, Wilson weight exp(β·½Tr U) per plaquette, periodic lattices. λ₀ > λ₁ ≥ … ≥ 0 are the eigenvalues of the one-step transfer matrix on all gauge-invariant functions of the slice L³, winding sectors included. L is even and at least 4. e(2) = 2 log Z(2;4,4,4) − log Z(4;4,4,4).

| Range | Box number | Result | Gap per step |
|---|---|---|---|
| 0 < β ≤ 1/2 | e(2) ≤ 359/10000 | λ₁ ≤ (835/1000)·λ₀ | ≥ 0.18 (Review 82) |
| 1/2 ≤ β ≤ 14/25 | e(2) ≤ 359/10000 | **λ₁ ≤ (835/1000)·λ₀** | ≥ 0.18 |
| 14/25 ≤ β ≤ 57/100 | e(2) ≤ 408/10000 | **λ₁ ≤ (91/100)·λ₀** | ≥ 0.094 |

The bounds are uniform in L.

**Method.** The step from the box number to all volumes is the one of Review 82 (its sections 2 and 8). New are three better estimates of the box number. Review 82 is used throughout: its flux weights N[f], the doubling step, the states s with eigenvalue κₛ ≤ u^{E(s)}, the kernel bounds B₂ and B₃, and the insertion bounds.

**Notation** (from Review 82). Plaquette weight f(U) = Σ(n+1)aₙχₙ(U) with a₀ = 1, aₙ = I_{n+1}(β)/I₁(β), u = a₁, bₙ = (n·aₙ₋₁ + (n+2)aₙ₊₁)/(n+1). F and F₂ are the slice weights on the 2³ and the 2² slice, K is the averaged convolution between slices, ef₂ ≥ E F₂², M ≥ E F², k = B₂ − 1. New: E₀ = Σ_{n even}aₙ⁴, E₁ = Σ_{n odd}aₙ⁴.

**Not claimed:** other boundary conditions, odd sides, non-cubic slices, uniqueness of the infinite-volume state, β > 57/100, or the continuum.

## 2. A lower bound for the 4⁴ torus

Review 82 used Z(4;4,4,4) ≥ 1. Now

> Z(4⁴) ≥ H²⁵⁶ · C⁻²⁵⁶ · R⁻⁶⁴ · P⁻¹⁶ · T⁻⁴,

where a side "2 free" has two sites and no periodic link:

| Symbol | Box | Needed |
|---|---|---|
| H | hypercube, all four sides 2 free | lower bound |
| C | cube, three sides 2 free | upper bound |
| R | ring (2 free, 2 free, 4) | upper bound |
| P | slab (2 free, 4, 4) | upper bound |
| T | torus (4, 4, 4) | upper bound |

*Proof.*
- Let Σ be a slice and T_Σ = F^{1/2}KF^{1/2} ≥ 0 its transfer matrix. Then Z(4 steps; Σ) = Tr T_Σ⁴ ≥ λ₀⁴.
- The trial vector F^{1/2} gives λ₀ ≥ ⟨1|FKF|1⟩/⟨1|F|1⟩ = Z(2 free; Σ)/Z(Σ).
- Apply this to the four directions in turn. Σ is (4,4,4), then (2 free,4,4), (2 free, 2 free,4) and the cube. The exponents are 4, 16, 64 and 256.
- The normalising factors cancel: 6144 − 1536 − 1280 − 1024 − 768 = 1536 plaquettes on both sides. ∎

**The cube.** C = Σ(n+1)²aₙ⁶ exactly, since its surface is a sphere.

**The hypercube.** H = ⟨1|FKF|1⟩ = Σₛκₛ⟨1|F|s⟩² with F the weight of the free cube. All terms are ≥ 0. Keeping s = 1 and the six faces χ₁(p), with κ = u⁴,

H ≥ C² + 6u⁴C₁², C₁ = Σ(n+1)²aₙ⁵bₙ.

**The ring.** Its slice is one square, with states χᵢ. So R = Tr W⁴ with W_{ij} = aᵢ⁴·Σ_l(l+1)a_l over |i−j| ≤ l ≤ i+j in steps of 2. The matrix element is at most (i+1)(j+1). So sequences with a label ≥ 5 add at most 4·72u²⁰·(Σ(n+1)²aₙ⁴)³.

**The slab.** P ≤ V₀⁴ + V₁⁴, where V₀ and V₁ are the weights of the slab (2 free,2,2) without and with flux through the plane of the two periodic directions.
*Proof.* That plane contains each of the two directions that are doubled. So the flux is the charge in both steps, and Tr_e(T⁴) ≤ (Tr_e T²)². ∎

Both weights come from the free direction as time, with the 2² slice. Its neutral states with E = 4 are 4 plaquettes, 2 pairs of parallel lines and 4 lines χ₂. With Q₂ = 4(Σaₙ³bₙ)² + 2(2Σaₙ²aₙ₊₁²)² + 4(Σ_{n≥1}aₙ⁴)²:

- V₀ ≤ E₀² + E₁² + u⁴Q₂ + u⁶(ef₂ − 1)
- V₁ ≤ 2E₀E₁ + u⁴Q₂ + u⁶(ef₂ − 1)

*The last term.* For a twist m = ± of the slice plane, the states with E ≥ 6 contribute X_m with 0 ≤ X_m ≤ u⁶(ef₂ − (E F_m)²), and E F_± = E₀ ± E₁. This mean can be below 1 for one twist, so the two weights are treated separately.
- V₀ contains the average of X₊ and X₋. The average of (E F_m)² is E₀² + E₁² ≥ 1.
- V₁ contains (X₊ − X₋)/2 ≤ X₊/2, and (E₀ + E₁)² ≥ 1. ∎

**The 4³ torus.** The doubling step of Review 82 in three dimensions, applied to two directions, and the last direction as time, starting from the weights W₀, w₁, w₂ of the 2³ torus in section 3. The flux-free weight is taken as at least 1 there.

## 3. The states with E = 4 in every charge sector

Review 82 separated these states only for charge zero on the 2³ slice. The census for one fixed charge vector is:

| Slice | Charge | States with E = 4 | Sum of sup\|s\|² |
|---|---|---|---|
| 2² | none | 10: see section 2 | 4·4 + 2·16 + 4·9 = 84 |
| 2² | one direction | 4 kinked loops | 16 |
| 2² | two directions | 4 crossing pairs of lines with 2 states each, 4 diagonal loops | 4·16 + 4·4 = 80 |
| 2³ | none | 54, as in Review 82 | 492 |
| 2³ | one direction | 16 kinked loops | 64 |
| 2³ | two directions | 8 crossing pairs with 2 states each, 8 pairs that do not meet, 8 diagonal loops | 8·16 + 8·16 + 8·4 = 288 |
| 2³ | three directions | none | 0 |

`recon85.py` enumerates the states and derives these sums from the link graphs.

*Crossing pair.* The space is spanned by χ₁(A)χ₁(B) and χ₁(AB). Write A = (a₀,**a**) and B = (b₀,**b**) as unit quaternions. An orthonormal basis is 4a₀b₀ and −4(**a·b**)/√3. So Σ|s|² = 16(a₀²b₀² + (**a·b**)²/3) ≤ 16. ∎

In Tr_e(T²) = Σκₛκₛ′|⟨s|F|s′⟩|², two states with E = 4 carry u⁸. If at least one has E ≥ 6, the factor is u⁶ times the kernel bound. This gives

- W₀ ≤ E₀² + E₁² + 2u⁴Q₂ + 2u⁶ef₂ + ef₂(84u⁸ + 2u⁶k)
- w₁ ≤ u⁴[2(Σaₙ⁴ + Σ_{n≥1}aₙ⁴)² + 2(2Σaₙ²aₙ₊₁²)²] + 16u⁶ef₂ + ef₂(16u⁸ + 2u⁶k)
- w₂ ≤ ef₂(80u⁸ + 2u⁶k)

for the 2³ torus, and for the 2⁴ torus, with Q₄ and M₂ as in Review 82 and M computed from the new weights at coupling 2β,

- x ≤ W₀² + 3w₁² + 4w₂² − 1 + 2u⁴Q₄ + 2u⁶M + 492u⁸M + 2u⁶M(B₃ − 1)
- y₁ ≤ u⁴M₂ + 32u⁶M + 64u⁸M + 2u⁶M(B₃ − 1)
- y₂ ≤ 288u⁸M + 2u⁶M(B₃ − 1)
- y₃ ≤ u⁶M(B₃ − 1)

## 4. Better lower bounds for the flux-free weight

For a flux b without charge the doubling step gives N[b] ≤ Σ(U + U)² − N[∅]. Review 82 used N[∅] ≥ 1. Now:

**Torus (4,2,2,2).** N[∅] ≥ (w + 24u⁴p²/v)⁴ with

- w = 1 + 8u⁴(2a₁)²,
- v = W₀ + 3w₁ + 4w₂,
- p = (2a₁ − Σ_{n odd}aₙ³bₙ)(1 − E₁) − 2ef₂(2u⁴ + u²k) > 0.

*Proof.*
- N[∅] is the average over the slice twists of Tr₀(T⁴) ≥ λ₀⁴, with λ₀ taken in the neutral sector. The trial vector F^{1/2} is neutral.
- As in section 2, λ₀ ≥ F̄ + u⁴Σ_p⟨1|F|χ₁(p)⟩²/F̄ over the 24 plaquettes, with F̄ = ∫F ≤ v.
- |⟨1|F|χ₁(p)⟩| ≥ p for every twist. By the insertion estimate of Review 82, the part with both states constant is (α ± α′)(E₀ ± E₁), where α ≥ 2a₁ is the sum of aₙ³bₙ over even n and α′ the sum over odd n. The rest is at most 2ef₂(2u⁴ + u²k). A twist on the plaquette p itself only changes the overall sign. Since p > 0, the square is at least p².
- The average of F̄ over the twists is the flux-free weight of the 2³ torus. The same expansion one dimension lower, keeping the constant and the four plaquettes of the 2² slice, gives at least E₀² + E₁² + 8u⁴(α² + α′²) ≥ w.
- Jensen's inequality for the fourth power finishes the proof. ∎

**Torus (4,4,2,2).** N[∅] ≥ (1 + 4u⁴(2a₁)²/Σaₙ⁴)¹⁶.
*Proof.* N[∅] ≥ (average of F̄)⁴ with slice (4,2,2). The average is the flux-free weight of that torus. With the side 4 as time and the 2² slice it is at least the average of (F̄₂ + u⁴Σ_p⟨1|F₂|χ₁(p)⟩²/F̄₂)⁴. Here F̄₂ ≤ Σaₙ⁴, and the averages of F̄₂ and of ⟨1|F₂|χ₁(p)⟩² are E₀ ≥ 1 and α² + α′² ≥ (2a₁)². Jensen again. ∎

## 5. Result

`reach85.py` evaluates all of this with integers, rounded outwards, on 18 cells. Numerators use the right end of a cell and denominators the left end.

| β | Largest exp e(2) − 1 | Allowed |
|---|---|---|
| 1/2 to 14/25 | 0.034358 | exp(359/10000) − 1 > 0.036552 |
| 14/25 to 57/100 | 0.041584 | exp(408/10000) − 1 > 0.041643 |

The rounds of Review 82 then run from side 4 to n = 63 in the first case and to n = 124 in the second. After that the box is doubled. The factor 11/5 per transverse step in a doubling is checked exactly, as a polynomial inequality for radii up to 1/24. ∎

**The margin at 57/100 is thin.** The next cell, up to β = 913/1600, is refused. So this version of the estimates stops at 0.57.

## 6. Sampled values (floating point, not part of the proof)

At β = 57/100, from the second reviewer's own program:

| Quantity | Sampled | Bound |
|---|---|---|
| log Z(4;4,4,4) | 0.0322 ± 0.0014 | ≥ 0.0296 |
| log Z(2;4,4,4) | 0.0160 ± 0.0007 | ≤ 0.0348 |
| Flux-free weight of (4,2,2,2), log | 0.0043 ± 0.0002 | ≥ 0.0034 |
| Flux-free weight of (4,4,2,2), log | 0.0076 ± 0.0004 | ≥ 0.0020 |

So the true box number is 0.000 ± 0.002, far below the proved bound. The loss is in the estimates, not in the criterion.

## 7. Earlier work

- The one-box criterion is not new; the references are in Review 82.
- Outside claims, not replayed here: Rajabu, gap above 0.23 for β ≤ 0.46; Kang, gap above 5.27·10⁻⁵ for β ≤ 0.56. **Corrected later the same day:** this note first said that no claim above 0.56 had been found. There are such claims: 0.67 to 0.79 (Stapleton, not supported as it stands) and 0.711 for another boundary condition. See [Review 90, section 6](REVIEW90.md).

## 8. What limits the range

About half of the bound x at β = 0.57 is the true leading term. The largest excess comes from bounding each state with E = 4 by its supremum and by E F². An explicit bound of the matrix elements between the 54 neutral states should give more. The estimated aim is β = 0.6 (not proved).

## 9. Replay

```
python3 -B -m unittest tests.test_review85 -v
PYTHONPATH=review82 python3 -B review85/reach85.py
```

The test takes about two minutes: normal and `-O` outputs, the frozen values, the three new steps in three-dimensional Z₂ gauge theory with exact integers, and eight negative controls.

## 10. Review status

- Written by an AI (Claude). A second AI reviewer, started without knowledge of the work, re-derived every inequality, compared note and program line by line and reproduced all 18 cells with its own interval arithmetic. It found three small gaps: the last term of the slab, the unchecked factor 11/5, and the unstated condition p > 0. All three are closed above. No number changed. It is an AI of the same family as the author, so shared blind spots are possible.
- `recon85.py` was written after that review and has not been read by the second reviewer.
- **Owner read:** Jesse Brown, the repository owner, stated on 23 December 2026 that he reviewed project reviews 85 and 86 as a human and agrees. This is inside the project.
- **No external review.**
- **The continuum mass gap is OPEN, and this result does not bear on it.**
