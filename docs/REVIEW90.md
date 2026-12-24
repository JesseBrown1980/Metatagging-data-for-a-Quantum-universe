# Review 90: the transfer gap for 16/25 ≤ β ≤ 33/50 (proof candidate, continues Reviews 82, 85 and 88)

Date: 2026-12-23. Programs in [`review90/`](../review90/). Expected outputs were frozen at `73886f3` before the import ([targets](REVIEW90-REPLAY-TARGETS.md)). **Post-exploration replication, not a prospective prediction.** Read [Review 82](REVIEW82.md), [Review 85](REVIEW85.md) and [Review 88](REVIEW88.md) first.

| Part | Evidence | Status |
|---|---|---|
| Box number on [16/25, 33/50] and the rounds up to all even sides | `reach90.py`, integers only | MEASURED_PASS |
| The same numbers from separate code; plaquettes and cubes enumerated | `recon90.py`, integers only | MEASURED_PASS |
| The new lemma in an exactly solvable model | `tests/test_review90.py` | MEASURED_PASS |
| Surface counts and the example against the product rule | `surfaces90.py`, integers only | MEASURED_PASS |
| The inequalities behind the numbers (section 3) | written proof below | WRITTEN PROOF by one AI, checked by the same AI; no second reviewer |

**Class: PROOF CANDIDATE. The checked homogeneous endpoint of this repository stays at β ≤ 17/50 (Review 72).**

## 1. Statement

SU(2) lattice gauge theory in four dimensions, Wilson weight exp(β·½Tr U) per plaquette, periodic lattices. λ₀ > λ₁ ≥ … ≥ 0 are the eigenvalues of the one-step transfer matrix on all gauge-invariant functions of the slice L³, winding sectors included. L is even and at least 4. e(2) = 2 log Z(2;4,4,4) − log Z(4;4,4,4).

| Range | Box number | Result | Gap per step |
|---|---|---|---|
| 0 < β ≤ 16/25 | e(2) ≤ 359/10000 | λ₁ ≤ (835/1000)·λ₀ (Reviews 82, 85 and 88) | ≥ 0.18 |
| 16/25 ≤ β ≤ 13/20 | e(2) ≤ 359/10000 | **λ₁ ≤ (835/1000)·λ₀** (Review 88 has 91/100) | ≥ 0.18 |
| 13/20 ≤ β ≤ 33/50 | e(2) ≤ 408/10000 | **λ₁ ≤ (91/100)·λ₀** | ≥ 0.094 |

The bounds are uniform in L.

**What is reused.** Everything of Review 88 except one ingredient: the lower bound of the flux-free weight of the torus (4,4,2,2).

**Not claimed:** other boundary conditions, odd sides, non-cubic slices, uniqueness of the infinite-volume state, β > 33/50, or the continuum.

## 2. The weak point

The smallest closed surface is a unit cube. Its weight is 4u⁶. The torus (4,4,2,2) has 256 cubes. The lower bound of Review 85 for its flux-free weight keeps, to leading order, only the 64 cubes that lie in a time slice. Review 88 named this as its weakest point. The new bound keeps all 256 to leading order.

## 3. The new lower bound

Notation of Reviews 82, 85 and 88. For the slice 2²: E₀ and E₁ are the sums of aₙ⁴ over even and odd n, α and α′ the sums of aₙ³bₙ over even and odd n. Also ef₂ ≥ E F₂², k = B₂ − 1 and b₁ = (1+3a₂)/2. Let ν₂ ≥ E F₂²χ₁(p)², an exact two-dimensional sum.

**Lemma C.** On the torus (4,4,2,2)

 N[∅] ≥ (w + u⁴(16p_a² + 32p_b²)/v)⁴, with

- w = (1 + 4u⁴(2a₁)²/Σaₙ⁴)⁴, the bound of Review 85 for the flux-free weight of (4,2,2),
- v = (W₀+w₁)² + 2(w₁+w₂)² + (2w₂)²,
- p_a = (2a₁ − α′)(1 − E₁)³ − ϱ_a and p_b = 2a₁(1 − E₁)⁴ − b₁u³k²ef₂², both > 0,
- ϱ_a = Tr(N·M³) − (α+α′)(E₀+E₁)³ for the 2×2 matrices M = [[E₀+E₁, c],[c, δ]] and N = [[α+α′, d],[d, ε]], where c² = u⁴(ef₂ − (1−E₁)²), d² = u⁴ν₂, δ² = u²k·ef₂, ε² = u²k·ν₂.

*Proof.*

1. **Reduction.** Take a long side as time and the slice Σ = (4,2,2), which has 48 plaquettes. N[∅] is the average over the 8 slice twists of Tr₀(T⁴) ≥ λ₀⁴. The trial vector F^{1/2} gives λ₀ ≥ F̄ + u⁴Σ_p⟨1|F|χ₁(p)⟩²/F̄ with F̄ = ∫F, as in Review 85. Jensen's inequality moves the average inside the fourth power. The average of F̄ is the flux-free weight of the torus (4,2,2), at least w.
2. **F̄ ≤ v.** Removing twists does not decrease a partition function. Without twists, Z(4,2,2) = Σ_e Tr_e(T⁴) ≤ Σ_e(Tr_e T²)² with the slice 2². The charge e is empty, one plane (two choices) or two planes. This gives the terms of v.
3. **Plaquettes containing the long side (32).** Read the long side as time. One link kernel is changed to K̃. It is still diagonal and positive, with the value 2a₁ on the constant and at most b₁u elsewhere (Review 88, Lemma A). So E Fχ₁(p) = Tr(C·K̃·G) up to sign, with G = F₂KF₂KF₂KF₂ ≥ 0 and C = ±1 on each charge sector. In the neutral sector every contribution is ≥ 0, and the constant alone gives 2a₁⟨1|G|1⟩ ≥ 2a₁(E F₂)⁴ ≥ 2a₁(1−E₁)⁴. The charged sectors can be negative, but by at most (b₁u·k·ef₂)·(u²k·ef₂), by Hilbert–Schmidt norms.
4. **Plaquettes of the short plane (16).** Now E Fχ₁(p) = Tr(C·F₂χ₁(p)·K·F₂·K·F₂·K·F₂·K) up to sign. Split each K into the constant state and the rest. With all four constant the value is at least (2a₁−α′)(1−E₁)³. For the other 15 patterns use norms:
   - constant to rest: at most c for F₂ and d for F₂χ₁(p), because only neutral states with κ ≤ u⁴ couple;
   - rest to rest: Hilbert–Schmidt norms δ and ε, because Σ_{s≠1}κₛ|s|² ≤ k at every field.

   The sum of the 15 bounds is ϱ_a. ∎

## 4. Result

`reach90.py` evaluates everything with integers, rounded outwards, on 8 cells.

| β | Largest exp e(2) − 1 | Allowed |
|---|---|---|
| 16/25 to 13/20 | 0.033921 | exp(359/10000) − 1 > 0.036552 |
| 13/20 to 33/50 | 0.041522 | exp(408/10000) − 1 > 0.041643 |

The rounds of Review 82 run to n = 63 in the first case and n = 124 in the second. ∎

`recon90.py` recomputes the numbers with separate code on 10 other cells. It finds the plaquettes and cubes by enumeration and adds the 15 patterns one by one. At β = 33/50 the flux-free weight is at least 1.01832; before it was 1.00465.

## 5. Tests

- **Exactly solvable model.** In Z₂ gauge theory the insertions on the 4×2×2 lattice are exact integers. Both bounds hold for all 96 values at each of the activities 1/20, 4/25 and 1/4, for all eight twists. Without the twist factors they fail in 48 of 96. The bounds w and v hold too.
- **Sampling (floating point, support only), SU(2) at β = 13/20.** Smallest mean of χ₁(p) over the twists tried: short plane 0.3178 against the bound 0.3143, long side 0.3197 against 0.3170.

## 6. Outside claims, checked again

Review 85 said that no claim above 0.56 had been found. **That is out of date.** Known claims, all unrefereed:

| Source | Range | Setting | Our view |
|---|---|---|---|
| D. Stapleton, [10.5281/zenodo.24737809](https://doi.org/10.5281/zenodo.24737809), 1 December 2026 | 0.67, 0.72, 0.79 | strong-coupling lattice; boundary conditions not stated in the abstract | not supported as it stands, see below |
| mentioned in Kang's preprint, source not found | 0.711 | infinite lattice, free boundary | not seen |
| D. Kang, v0.3.2, 20 December 2026 | 0.56 | periodic, even sides ≥ 32 | not replayed |
| H. T. Rajabu, 19 December 2026 | 0.46 | periodic, sides ≥ 5 | not replayed |

**The claim 0.79.** Only abstracts could be read. The method is a gas of closed surfaces: small ones are counted, large ones are bounded by a tail. On 4 December the author published an audit of his papers #103 and #105 (indexed at globalresearchspace.com, W7244488000). It reports four fatal errors in #105, the SU(3) paper with the same three tails, and a corrected SU(3) range of 0.233 instead of 2.80. By its record number, #103 is most likely the SU(2) paper (our inference).

Two of these points are checked here exactly, in `surfaces90.py`:

- closed surfaces through one plaquette of Z⁴: c(6) = 4, c(10) = 60, c(12) = 320, as in his correction;
- surfaces without a common plaquette do not multiply, for SU(2) either. Take a plaquette P and the open boxes on it in the directions +2, −2 and +3. The first two together have area 10 and weight 4u¹⁰, the third with P has area 6 and weight 4u⁶. Together they weigh 32u¹⁶, not 16u¹⁶, because ∫χ₁⁴ = 2.

This does not show that there is no gap at 0.79. It shows that a proof using that product rule fails. The proofs of Reviews 82, 85, 88 and 90 do not use it: they never split a configuration into separate surfaces.

**No priority or record is claimed.**

## 7. What limits the range

At β = 33/50 the upper bound of Z(2;4,4,4) dominates. The weight with two charges still uses the crude bound 288u⁸M. Bounding its matrix elements one by one, as Review 88 did for the neutral states, is the next step of the same kind.

## 8. Replay

```
python3 -B -m unittest tests.test_review90 -v
PYTHONPATH=review82:review85:review88 python3 -B review90/reach90.py
```

The test takes about three minutes: normal and `-O` outputs, the frozen values, the exact model, the checks of Review 89 and eight negative controls.

## 9. Review status

- Written by an AI (Claude) and checked by the same AI. **No second AI reviewer, no owner read and no documented external review of Review 90 are recorded.** It builds on Review 88, which has no second AI reviewer either. Reviews 82 and 85 were re-derived by a second AI reviewer.
- **Reading reported by the owner (23 December 2026):** a friend, whom the owner describes as an expert, read Reviews 88, 89 and 90 and found them in order. No name, no field and no written comments were given, so this is recorded as reported and not as an external review.
- Where a reader should push: in step 3 of Lemma C, the positivity of the neutral sector and the bound of the charged ones; in step 4, the 15 patterns.
- **The continuum mass gap is OPEN, and this result does not bear on it.**
