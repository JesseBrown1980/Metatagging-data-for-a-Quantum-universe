# Strong-end decimation V1 (rank 1): exact quarter decimation of 4D SU(2) Wilson theory

Date: 2026-12-20. Status: mathematical software verification, integer only (`float_used=0`).

Labels follow `AGENT-DISCIPLINE.md`:
- **MEASURED:** checked by integer arithmetic in `strong_end_decimation_exact.py`;
- **NAMED:** classical, cited, not re-proved;
- **CONJECTURE:** stated, untested.

## What this move does

[Strong-end Dobrushin V1](STRONG-END-DOBRUSHIN-V1.md) proved mixing for the Wilson action at β < 1/9 directly. This document makes one exact transformation first, then applies Dobrushin's criterion to the result. That is rank 1 of the backward board: an exactly transformed theory lands in the certified mixing region at a larger β.

**Result (MEASURED).** After the exact decimation, the Dobrushin coefficient of the remaining links satisfies

  α_R ≤ ((75/4)·β² + (693/8)·β⁴)·exp(9β²).

| β | bound on α_R | Check α_R < 1 |
|---|---|---|
| 1/9 | ≈ 0.2734 | MEASURED_PASS |
| 9/50 = 0.18 | ≈ 0.9349 | MEASURED_PASS |
| 23/125 = 0.184 | ≈ 0.9955 | MEASURED_PASS |
| 37/200 = 0.185 | ≈ 1.0112 | MEASURED_FAIL (the certificate stops; nothing is claimed about mixing) |

The decimals are truncated values of exact rationals.

**Where this leaves the threshold.**
- Mixing threshold for the Wilson action: 1/18 classically, 1/9 at rank 0, now 23/125 at rank 1.
- Fundamental activity: u(1/9) ≈ 0.02776, now u(23/125) ∈ [0.045935, 0.045936].
- The rank-1 bound is below the rank-0 bound 9β for every β tested in (0, 1/9).

## Construction

1. **A perfect plaquette cover (MEASURED, exhaustive).**
   - The 2-periodic set S takes, at each site x, the link in direction COVER[x mod 2] (table in the code). So one S-link leaves every site, a quarter of all links, four per direction in each 2⁴ cell.
   - Every plaquette contains exactly one S-link. This is checked on all 96 plaquettes of the cell, on all 1536 plaquettes of the 4⁴ torus, and on a window of ℤ⁴ in the tests.
   - The pattern was found by exact-cover search. Counting confirms the density: each plane (μ,ν) needs 2s_μ + 2s_ν = 1, so s_μ = 1/4.

2. **Exact integration (MEASURED identity).**
   - Each S-link s appears only in its own 6 plaquettes, and no other S-link appears in them. So given the remaining links R, the S-links are independent, each with density ∝ exp(β⟨u, x_s⟩) on S³, where x_s is the sum of its 6 staples.
   - Integrating gives ∫ exp(β⟨u, x⟩) du = 2I₁(β|x|)/(β|x|). The moments of uniform S³ are E[u₁^{2k}] = Catalan(k)/4^k, from the exact recursion m_{k+1} = m_k·(2k+1)/(2k+4). They match the series of 2I₁(z)/z coefficient by coefficient (checked to order 60).
   - Hence the law of R is ∝ Π_{s∈S} G(|x_s|), with G(r) = 2I₁(βr)/(βr). **Every plaquette has been absorbed**, and what remains is second order in β.

3. **Structure (MEASURED, exhaustive over the 48 R-links of the cell).**
   - Each R-link e lies in 6 plaquettes with 6 distinct S-links.
   - For each such s, the 18 links of s's six staples are R-links: 2 share e's staple and 15 lie in the other five.
   - All are within 2 lattice units of e.

4. **Lemmas on h(r) = g′(r)/r = β²·I₂(z)/(z·I₁(z)), where g = log G and z = βr (MEASURED; closed-form coefficients for every order, checked to order 400).**
   - **H1:** z·I₁ − 4I₂ has coefficients 2k/(k!(k+2)!) ≥ 0. Hence h ≤ β²/4, and g′ ≤ (3/2)β² for r ≤ 6.
   - **H2:** 96I₂ − (24 − z²)·z·I₁ has coefficients 8k(k+4)(k−1)/(k!(k+2)!) ≥ 0. Hence h ≥ β²(1/4 − z²/96), so on r ≤ 6 the oscillation of h is at most (3/8)β⁴.

5. **Influence of one neighbour.**
   - The conditional density of e is ∝ e^Φ with Φ = Σ_{j=1}^{6} g(|c_j + A_j u|). Each |x_j| varies by at most 2 as u ranges over S³, so osc Φ ≤ 6·2·(3/2)β² = 18β², and the density relative to Haar is at most e^{18β²}.
   - Changing e′ changes one staple of each S-link it touches. Interpolate that staple linearly (it stays inside the unit ball). Then:
     - TV ≤ ½·sup_t √Var_{p_t}(∂_tΦ);
     - Var_p ≤ e^{18β²}·Var_unif (the Holley–Stroock comparison);
     - ∂_t g = h(r)·⟨x, ∂_t x⟩, and for a uniform u on S³, E⟨w, u⟩² = |w|²/4.
   - **e′ in another staple:** ∂_t x = d with |d| ≤ 2, and |⟨c, d⟩| ≤ 10, so √Var_unif ≤ β²/4 + 5·osc h.
   - **e′ in e's own staple a·u·b** (conjugates are handled the same way): the part linear in u has a coefficient of norm at most |c|·|a′ − a| ≤ 10. The remaining part ⟨a_t u b, (a′−a) u b⟩ = ⟨a_t, a′ − a⟩ does not depend on u. So √Var_unif ≤ (5/4)β² + osc h.

6. **Sum.**
   - α_R ≤ 6·½·e^{9β²}·[2((5/4)β² + osc h) + 15(β²/4 + 5·osc h)] = e^{9β²}·((75/4)β² + 231·osc h).
   - With osc h ≤ (3/8)β⁴ this is the displayed bound.
   - exp(9β²) is bounded above by a partial sum plus a geometric tail, in rationals. ∎

**Consequences (NAMED, classical).**
- Dobrushin uniqueness and the covariance estimate apply to the law of R. Interacting links are within 2 lattice units, so covariances decay at least like α_R^{r/2} over r lattice units, uniformly in volume.
- Given R the S-links are independent, so Cov(f, g) = Cov_R(E[f|R], E[g|R]) for observables that share no S-link. The decay therefore carries over to the full Wilson measure.
- With reflection positivity, this gives a transfer gap of at least −log(α_R)/2 per lattice unit for β ≤ 23/125.

## Controls

- Changing one cover entry breaks the exact cover.
- The bound at 37/200 fails.
- The exponential bound is checked against e^{1/2} to ten digits.
- The rank-1 bound is checked below the rank-0 bound 9β at 59 rational points.

**Untrusted floating-point cross-check (outside this repository).** A Monte Carlo estimate of one same-staple influence at β = 0.18, maximised over 40 configurations with |c| = 5, gave 0.0166. The certified per-term bound is 0.0274.

## Scope and next gates

- **Scope.**
  - Wilson action, one exact decimation step.
  - Spatial blocking, and the effective actions after further steps, are NOT_TESTED.
  - Ranks 2–40 of the finite board and the continuum mass gap are OPEN.
- **Gate S1 (sharper constants).**
  - The Holley–Stroock factor e^{9β²} and the Cauchy–Schwarz step are the main losses.
  - The exact first absolute moment and a log-concavity comparison should both lower the bound.
  - CONJECTURE until checked.
- **Gate S2′ (rank 2).**
  - The law of R is a theory of 6-link "double-staple" interactions.
  - Look for a second exactly integrable subset of R, links whose G-factors factorise given the rest, and repeat.
  - Whether such a subset exists is an exact-cover question of the same kind.
- **Gate S3.** Finite-box (Dobrushin–Shlosman) criteria for the law of R.
