# Review 88: the transfer gap for 14/25 ≤ β ≤ 13/20 (proof candidate, continues Reviews 82 and 85)

Date: 2026-12-23. Programs in [`review88/`](../review88/). Expected outputs were frozen at `6ef6b80` before the import ([targets](REVIEW88-REPLAY-TARGETS.md)). **Post-exploration replication, not a prospective prediction.** Read [Review 82](REVIEW82.md) and [Review 85](REVIEW85.md) first.

| Part | Evidence | Status |
|---|---|---|
| Box number on [14/25, 13/20] and the rounds up to all even sides | `reach88.py`, integers only | MEASURED_PASS |
| The same numbers from separate code; states and regions derived | `recon88.py`, integers only | MEASURED_PASS |
| Both new lemmas in an exactly solvable model | `tests/test_review88.py` | MEASURED_PASS |
| The inequalities behind the numbers (sections 2 to 4) | written proof below | WRITTEN PROOF, by one AI and re-derived by the same AI; no second reviewer |

**Class: PROOF CANDIDATE. The checked homogeneous endpoint of this repository stays at β ≤ 17/50 (Review 72).**

## 1. Statement

SU(2) lattice gauge theory in four dimensions, Wilson weight exp(β·½Tr U) per plaquette, periodic lattices. λ₀ > λ₁ ≥ … ≥ 0 are the eigenvalues of the one-step transfer matrix on all gauge-invariant functions of the slice L³, winding sectors included. L is even and at least 4. e(2) = 2 log Z(2;4,4,4) − log Z(4;4,4,4).

| Range | Box number | Result | Gap per step |
|---|---|---|---|
| 0 < β ≤ 14/25 | e(2) ≤ 359/10000 | λ₁ ≤ (835/1000)·λ₀ (Reviews 82 and 85) | ≥ 0.18 |
| 14/25 ≤ β ≤ 16/25 | e(2) ≤ 359/10000 | **λ₁ ≤ (835/1000)·λ₀** | ≥ 0.18 |
| 16/25 ≤ β ≤ 13/20 | e(2) ≤ 408/10000 | **λ₁ ≤ (91/100)·λ₀** | ≥ 0.094 |

The bounds are uniform in L. The weaker value 91/100 that Review 85 has between 14/25 and 57/100 is replaced.

**What is reused.** The criterion and the rounds to all even sides (Review 82), the doubling step, the lower bound of the 4⁴ torus and the lower bounds of the flux-free weights (Review 85). Only the estimates on the 2³ slice are new.

**Notation** is that of Reviews 82 and 85. F is the weight on the 2³ slice, F₂ on the 2² slice, κₛ ≤ u^{E(s)}, ef₂ ≥ E F₂², M ≥ E F², k = B₂ − 1. v = W₀ + 3w₁ + 4w₂ bounds E F for every twist.

**The waste that is removed.** Review 85 bounds Σ|⟨s|F|t⟩|² over the 54 neutral states with E = 4 by 492·M, about 7800 at β = 13/20. The sampled value is about 65. It is now at most 165.

**Not claimed:** other boundary conditions, odd sides, non-cubic slices, uniqueness of the infinite-volume state, β > 13/20, or the continuum.

## 2. Every matrix element on its own

**Lemma A (insertion with norms).** Let g be a product of class functions of plaquettes and winding curves, with character coefficients ≥ 0. Choose a time direction d that is not the direction of a curve in g. Let g₀ and g₁ be the parts on the two slices. At most one plaquette of g may contain d, and its function must be χ₁. Put

- Nᵢ² = E F₂²gᵢ², N = N₀N₁,
- m = E F₂g₀ · E F₂g₁, both without twist,
- b₁ = (1 + 3a₂)/2.

If g₀ and g₁ have different charges, E F g = 0. Otherwise let c be the number of directions in which g₀ is charged. For every twist |E F g| is at most:

| Case | Bound |
|---|---|
| no plaquette contains d, c = 0 | m + 2u⁴N + min(u²kN, (u⁴ + 2u⁶)√(L₀L₁) + u⁴kN) |
| no plaquette contains d, c = 1 | N(2u² + u²k) |
| no plaquette contains d, c = 2 | N(2u⁴ + u²k) |
| one plaquette contains d, c = 0 | 2u·m + N[(1+u²)u³ + 2u⁵ + b₁u·k] |
| one plaquette contains d, c = 1 | N[b₁u + 2u³ + b₁u·k] |
| one plaquette contains d, c = 2 | N[(1+u²)u³ + 2u⁵ + b₁u·k] |

Here Lᵢ = Σ_P E F₂²gᵢ²χ₁(P)² over the four winding lines P of the 2² slice.

*Proof.*
- E F g = Σ_{s,t}κₛκ′ₜ⟨s|F₂g₀|t⟩⟨t|F₂g₁|s⟩, up to signs from twists. Without a plaquette containing d, κ′ = κ.
- *Both states constant:* m. This term vanishes if the parts are charged. A twist only changes signs of terms that are ≥ 0 without it.
- *Exactly one constant:* the other state has the charge of g₀. So E ≥ 4 for c = 0 or 2, and E ≥ 2 for c = 1. By Cauchy–Schwarz and Σₛ|⟨1|F₂g|s⟩|² ≤ E F₂²g², each of the two terms is at most N times the largest κ.
- *None constant:* one factor κ ≤ u² is taken out. The rest is at most (Σκₛ‖F₂g₀s‖²)^{1/2}(Σκₛ‖F₂g₁s‖²)^{1/2} ≤ kN, since Σ_{s≠1}κₛ|s|² ≤ k at every field.
- *Sharper for c = 0:* s and t have the same charge. Both with E = 2: the factor is u⁴, and Cauchy–Schwarz over the four lines gives √(L₀L₁). One with E = 2 and one with E ≥ 4: the factor is u⁶, twice, with the same root. Both with E ≥ 4: the factor is u⁴, then kN.
- *One plaquette contains d:* it sits over one link l and multiplies the kernel of l by χ₁. The kernel stays diagonal, with aₙ replaced by bₙ on l. For the constant state this gives b₀ = 2u. For n ≥ 1, bₙ ≤ (1+u²)uⁿ⁻¹, because aₙ ≤ uⁿ. So κ′ ≤ (1+u²)u^{E−1} if l carries a label, and κ′ ≤ 2u·u^E if it does not. A state with E = 2 can only have label 1 on l, so there κ′ ≤ b₁u. The programs check that b₁u is the largest of these for E ≥ 2. ∎

**The two-dimensional values** m, Nᵢ, Lᵢ are exact sums over one label per region of the slice.
- *Curves in one direction.* Parallel curves that do not cross cut the slice into regions. The value is the sum over the labels n_R of the regions of Π ĥₚ(n_R) over the plaquettes and Π⟨n_R|φ|n_{R′}⟩ over the curves, where ĥ(n) = ∫hχₙ/(n+1). To see this, write the second curve as the first times the plaquettes between them. The weight then becomes a chain of convolutions of class functions that closes up to conjugation. For F₂² the plaquette weight is that of coupling 2β times z(2β)/z(β)².
- *Curves in both directions.* For Nᵢ² and Lᵢ the curves of one direction are replaced by their supremum, and the better choice is taken. For m, Cauchy–Schwarz with the positive weight F₂ separates the directions. For one line in each direction the slice is one commutator, and |E F₂φ(P)ψ(Q)| ≤ ∫φ∫ψ + sup φ·sup ψ·Σ_{n≥1}(n+1)²aₙ⁴.
- Large labels are bounded by explicit tails.

**The block.** For two different states s and t the function s·t is such a product. The programs take the best admissible d for each of the 54·53/2 pairs. For two plaquettes of different orientation, d is the normal of one of them. On the diagonal, χ₁² = 1 + χ₂ and χ₂² = 1 + χ₂ + χ₄, and the constant part is bounded by v. The same lemma gives sharper values for Q₄ (one state constant) and M₂ (the four lines of one direction).

**Winding lines against kinked loops** (charge in one direction, 4·16 pairs).
- *Line and loop in the same plane (32 pairs).* They bound one plaquette on one side and three on the other. Lemma A applies with c = 0.
- *In different planes (32 pairs).* Each slice carries one curve, and a kinked loop alone has the same norm as a line. Lemma A applies with c = 1.

## 3. The kernel bound for one charge

In Review 85, B₃ − 1 bounds Σκₛ|s(U)|² over the non-constant states of all charges. Most of it comes from the charged winding lines.

**Lemma B.** Let H_j = E z(2β|g₁+…+g_j|)³ with independent uniform unit quaternions, H₀ = 1. On the 2³ slice, for every field U,

Σ_{s neutral}κₛ|s(U)|² ≤ K₀ := [H₃^{4/3} + 3H₂^{4/3} + 3H₁^{4/3} + 1]/(8z(β)²⁴),

and every other charge sector has the same bound. On the 2² slice the bound is [H₂ + 2H₁ + 1]/(4z(β)⁸), with squares instead of cubes in H_j.

*Proof.*
- The neutral part of the kernel is the mean of K(U,σU) over the 2³ centre signs σ, one per direction. A charged sector is the same mean with characters ±1 as weights. Since K(·,·) ≥ 0, it is not larger.
- As in Review 82, integrate the black sites and apply Hölder on the white sites. For given σ this gives Πₓ Yₓ(σ)^{1/3} over the four black sites, with Yₓ(σ) = E_g z(β|Σ_d S_d|)³. In each direction d two links join x to the same neighbour. With rotations R and R′, and with the sign on exactly one of them, S_d = Rg_d ± R′g_d = p ± q, where p and q are unit vectors.
- Hölder over σ reduces the claim to one site: Σ_σY(σ)^{4/3} ≤ Σ_D H_{|D|}^{4/3} over the subsets D of directions.
- *One direction.* Fix the others. z(β|w|)³ is a mean of exp(βw·h), with h a sum of three unit vectors. The other terms are symmetric. So after averaging over them the dependence on w = S_d is ψ(w) = ∫cosh(βw·h)dμ(h) with μ ≥ 0. With P = βp·h and Q = βq·h:

 cosh(P+Q) + cosh(P−Q) = 2cosh P cosh Q ≤ cosh²P + cosh²Q = ½cosh 2P + ½cosh 2Q + 1.

 Now average over g_d. Both p and q are uniform, so E ψ(p+q) + E ψ(p−q) ≤ E ψ(2g) + ψ(0). By convexity each term on the left is also at most E ψ(2g).
- If the larger element and the sum of one pair are at most those of another pair, the same holds for the sums of their 4/3 powers. So replacing (p+q, p−q) by (2g, 0), one direction after the other, does not decrease Σ_σY^{4/3}. In the end direction d is either present with 2g_d or absent. ∎

At β = 13/20 the bound for the non-constant neutral states falls from 3.93 to 0.52.

## 4. The sums

Let k₀ = min(B₃, K₀) − 1 for charge zero and k_e = min(B₃ − 1, K₀) for a charged sector. Splitting the states into E = 2, E = 4 and E ≥ 6 gives

- x ≤ W₀² + 3w₁² + 4w₂² − 1 + 2u⁴Q₄ + 2u⁶(M − 1) + u⁸·Block + ϱ(492, k₀)
- y₁ ≤ u⁴M₂ + 2u⁶·Kink + 32u⁸M + 64u⁸M + ϱ(64, k_e)
- y₂ ≤ 288u⁸M + ϱ(288, k_e) and y₃ ≤ u⁶M k_e
- ϱ(n, k) = min(2u⁶Mk, 2n·u¹⁰M + u⁶Mk)

Reasons:
- *2u⁶(M − 1).* For one twist, the constant against all states with E ≥ 6 gives at most E F² − (E F)². The mean of (E F)² over the twists is ΣW² ≥ W[∅]² ≥ 1.
- *32u⁸M.* A winding line against E ≥ 6, twice. There are four lines, and χ₁² ≤ 4.
- *ϱ.* Pairs in which at least one state has E ≥ 6. Either all at once, or E = 4 against E ≥ 6 with u¹⁰ and both E ≥ 6 with u⁶κ.
- The weights W₀, w₁, w₂ of the 2³ torus, at β and at 2β, use the same splitting, with ef₂ for M, the numbers 84, 16 and 80, and the two-dimensional K₀.

In the lower bounds of the flux-free weights the remainder of the plaquette insertion is the one of Lemma A.

## 5. Result

`reach88.py` evaluates everything with integers, rounded outwards, on 17 cells.

| β | Largest exp e(2) − 1 | Allowed |
|---|---|---|
| 14/25 to 16/25 | 0.035188 | exp(359/10000) − 1 > 0.036552 |
| 16/25 to 13/20 | 0.041630 | exp(408/10000) − 1 > 0.041643 |

The rounds of Review 82 run to n = 63 in the first case and n = 124 in the second. ∎

`recon88.py` recomputes the numbers with separate code. It finds the states by enumeration, recognises plaquettes, lines and loops from their links, and finds the regions between curves by a flood fill, so the areas 1 and 3 are derived. At β = 13/20 it gives the same row, block, line and kernel sums as `reach88.py` to all printed digits. Its sum for the kinked loops is smaller, 1.275 against 1.435, because it uses the sharper form of Lemma A there too.

**The margin at 13/20 is thin.** This version of the estimates stops there.

## 6. Tests

**Exactly solvable model.** In Z₂ gauge theory all matrix elements on the 2³ slice are finite integer sums. Lemma A holds for all 3932 elements at each of the three plaquette activities 1/20, 4/25 and 1/4. Without its remainder it fails in 2178 of them, so the test is sensitive. Lemma B holds for every charge at the same activities.

**Sampling (floating point, support only), SU(2) at β = 13/20:**

| Quantity | Sampled | Bound |
|---|---|---|
| Sum of the constant against 54 states | 2.58 | 2.71 |
| Block of the 54 states | 65 | 165 |
| Lines among themselves | 4.10 | 4.20 |
| Lines against kinked loops | 0.89 | 1.28 |
| Neutral kernel, largest of 14 fields | 1.392 ± 0.005 | 1.518 |
| Flux-free weight of the 2⁴ torus, log | 0.00433 ± 0.00012 | 0.00559 |
| One plane of flux on the 2⁴ torus | 0.0028 ± 0.0001 | 0.0039 |

More than 9000 single matrix elements were compared as well. None exceeds its bound beyond the sampling error.

## 7. What limits the range

The lower bound of the flux-free weight of the torus (4,4,2,2) catches only a quarter of the true value. Repairing it should give about 0.01 more in β (estimate). After that the leading terms of x and the bound M at coupling 2β dominate.

## 8. Replay

```
python3 -B -m unittest tests.test_review88 -v
PYTHONPATH=review82:review85 python3 -B review88/reach88.py
```

The test takes about three minutes: normal and `-O` outputs, the frozen values, both lemmas in Z₂ gauge theory with exact integers, and eight negative controls.

## 9. Review status

- Written by an AI (Claude). At the owner's request the same AI re-derived every step, wrote `recon88.py`, and tested both lemmas in the exact model. It found no error in the result. **This is a self-check, not an independent review.**
- **Reading reported by the owner (23 December 2026):** a friend, whom the owner describes as an expert, read Reviews 88, 89 and 90 and found them in order. No name, no field and no written comments were given, so this is recorded as reported and not as an external review.
- **No second AI reviewer, no owner read and no documented external review of Review 88 are recorded.** Reviews 82 and 85, on which it builds, were re-derived by a second AI reviewer, and the owner has read Review 85.
- Where a reader should push: the case of Lemma A with a plaquette that contains the time direction; the equal charges of s and t in its sharper form; the step with 4/3 powers in Lemma B.
- **The continuum mass gap is OPEN, and this result does not bear on it.**
