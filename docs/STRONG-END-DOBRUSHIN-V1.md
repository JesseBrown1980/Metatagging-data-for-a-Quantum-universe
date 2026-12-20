# Strong-end Dobrushin V1: exact mixing certificate for 4D SU(2) Wilson lattice gauge theory

Date: 2026-12-20. Status: mathematical software verification, integer only (`float_used=0`).

Labels follow `AGENT-DISCIPLINE.md`:
- **MEASURED:** checked by integer arithmetic in `strong_end_dobrushin_exact.py`, receipt below;
- **NAMED:** a classical theorem cited and used, not re-proved here;
- **CONJECTURE:** stated, untested.

## Why this exists

This is the first move from the strong-coupling end of the finite-universe board (the "mate" side of the reverse proof construction, YM4-RPC).

A deterministic reversible frame step cannot carry a mass gap. `FRAME-OPERATOR-GAUGE-V1` proves that its permutation spectrum lies on the unit circle. The frames must instead be the positive transfer operator of a lattice action.

The end region of the board is a region of actions where exponential clustering is proved. Here that region is certified for the SU(2) Wilson action itself, with exact integers.

This answers gate 2 of `FRAME-OPERATOR-GAUGE-V1.md`: "the original continuous SU2 Wilson transfer … with certified character tails".

## Statement

**MEASURED.**
- Take the SU(2) Wilson action S = β Σ_P (1 − tr(U_P)/2) on ℤ⁴, in any finite volume or in infinite volume, with 0 ≤ β ≤ 1/3.
- Dobrushin's interdependence coefficient of the single-link conditional laws satisfies **α ≤ 9β**.
- Hence **α < 1 for every β < 1/9.**

**NAMED (classical consequences).**
- *Dobrushin's uniqueness theorem:* the infinite-volume Gibbs measure is unique.
- *The Dobrushin–Föllmer covariance estimate:* covariances of local observables decay at least like α^r over r lattice units, uniformly in volume. Links that share a plaquette are at most one lattice unit apart.
- *With reflection positivity of the Wilson action:* the transfer operator's gap is at least −log α per lattice unit. That is at least log 2 at β = 1/18, and at least log(10/9) at β = 1/10.

**Calibration.**
- The crude oscillation bound, TV ≤ tanh(osc/4) with osc ≤ 4β, gives α ≤ 18β. That is the classical threshold β < 1/18.
- The covariance argument below halves the constant, so the threshold doubles to 1/9.
- The fundamental character activity u(β) = I₂(β)/I₁(β) moves from [0.013887, 0.013888] at β = 1/18 to [0.027763, 0.027764] at β = 1/9.
- This is not claimed as new.

## Proof

1. **Geometry (MEASURED, exhaustive).** A link lies in 6 plaquettes. It shares a plaquette with 18 other links, each in exactly one common plaquette.

2. **Conditional law.**
   - With unit quaternions u ∈ S³ (Haar measure is uniform on S³), each plaquette term through the link is (β/2)·tr(U X_P) with X_P ∈ SU(2), using tr(M) = tr(M⁻¹) on SU(2).
   - Since tr(U X) = 2⟨u, x̄⟩, the conditional density is e^{β⟨u, y⟩}/Z with |y| ≤ 6.
   - Changing one neighbouring link changes one staple, so y → y + d with |d| ≤ 2.

3. **Total variation along the segment.** Let y_t = y + t·d and let p_t be the corresponding law. Then ∂_t log p_t = β⟨u − m_t, d⟩, so

   TV(p₀, p₁) ≤ ½ ∫₀¹ E_t|∂_t log p_t| dt ≤ (β/2)·|d|·sup_t √(λ_max Cov_t).

   Along the segment |y_t| ≤ 6, because the changed staple moves on a chord of the unit sphere.

4. **Covariance on S³.**
   - By the O(3) symmetry about y_t, Cov_t = diag(Var t, v⊥, v⊥, v⊥). Here t = ⟨u, ŷ_t⟩ has density ∝ √(1 − t²)·e^{xt}, with x = β|y_t|.
   - With f(x) = ∫ e^{xt}√(1 − t²) dt = π I₁(x)/x:
     - E t = I₂/I₁;
     - E t² = (I₂/x + I₃)/I₁;
     - v⊥ = (1 − E t²)/3.

5. **Lemma A (MEASURED to order 400; closed form for all orders): E t² ≥ 1/4 for every x ≥ 0.**
   - The coefficient of (x/2)^{2k+1} in I₂/x + I₃ − I₁/4 is ½/(k!(k+2)!) + 1/((k−1)!(k+2)!) − ¼/(k!(k+1)!) = (3k/4)/(k!(k+2)!) ≥ 0.
   - So v⊥ ≤ 1/4.

6. **Lemma B (MEASURED): Var t ≤ 1/4 for 0 ≤ x ≤ 2.**
   - 1/4 − Var t = D(x)/I₁(x)², with D = I₁²/4 − I₁(I₂/x + I₃) + I₂².
   - The exact coefficients of D in powers of x/2 up to order 122 are: d₂ = 0, d₄ = 1/8, d₆ = 7/96. Every one is nonnegative, and the odd ones vanish.
   - **Tail.** Every coefficient of a product I_a·I_b at a given order is at most B(k) = (2^k/k!)². Hence |d_p| ≤ 3B(p/2 − 2). Since B(k+1) ≤ B(k)/2 for k ≥ 2, the tail beyond order 122 is at most 6B(60), and the integer check confirms 6B(60) < 1/8.
   - So for 0 ≤ x ≤ 2: D(x) ≥ (x/2)⁴·(1/8 − 6B(60)) ≥ 0.

7. **Conclusion.**
   - For β ≤ 1/3 we have x ≤ 6β ≤ 2, so λ_max(Cov_t) ≤ 1/4, so TV ≤ (β/2)·2·(1/2) = β/2.
   - Therefore α ≤ 18·β/2 = 9β. ∎

## Receipt and controls

`python3 -B strong_end_dobrushin_exact.py` prints the receipt `STRONG-END-DOBRUSHIN-V1-RECEIPT.hbp`. Every check carries a three-valued verdict:
- β = 1/18, 1/12 and 1/10 give MEASURED_PASS, with α ≤ 1/2, 3/4 and 9/10.
- At β = 1/9 the bound equals 1, so the check is MEASURED_FAIL. This is a statement about this certificate, not about mixing.
- β = 1/3 is MEASURED_FAIL with bound 3.
- β = 1/2 is NOT_MEASURED, reason BUDGET: Lemma B is certified only for x ≤ 2.

The tests include independent recounts and the following controls:
- a short series (order 8) whose tail bound does not certify;
- the exact boundary at β = 1/9;
- a sweep of 59 rational β values.

The character tails needed for gate 2 are also certified: characters up to dimension 9 (β = 1/18) and 11 (β = 1/8) carry everything above 10⁻²⁰.

**Untrusted floating-point cross-check (outside this repository).**
- A sampled supremum of the one-neighbour total variation at β ∈ {1/18, 1/10, 1/9, 1/3} is 0.848 times the certified β/2.
- 0.848 is (4/(3π))/(1/2), the ratio of E|u₁| to √(1/4) on S³. So the certificate is sound, and its constant can be sharpened.

## Scope and next gates

- **Scope.** Wilson action only, strong coupling only.
  - The effective actions produced by blocking are NOT_TESTED.
  - The 40-rank finite board is OPEN, and so is the Clay continuum mass gap.
- **Gate S1 (sharper constant).**
  - Replace Cauchy–Schwarz by the exact first absolute moment over tilted laws. At x → 0 that is 4/(3π), which would give α ≤ (24/π)·β, a threshold of about π/24 ≈ 0.131.
  - Needs certified two-dimensional disk integrals (projections of uniform S³ onto a plane are uniform on the disk).
  - CONJECTURE until checked.
- **Gate S2 (rank 1 of the board).**
  - Integrate one link exactly through characters, using Clebsch–Gordan sums with certified tails. Then show that the Wilson action at some β₁ > 1/9 lands in the Dobrushin region after that exact step.
  - The budget is sup_e Σ_{Γ∋e}(|Γ| − 1)·osc(J_Γ W_Γ)/2.
- **Gate S3.** Finite-box (Dobrushin–Shlosman) criteria on a plaquette box and a cube box.
