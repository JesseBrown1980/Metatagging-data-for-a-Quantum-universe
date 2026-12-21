# Strong-end Wasserstein V1 (rank 0): Dobrushin's criterion in Kantorovich form

Date: 2026-12-21. Status: mathematical software verification, integer only (`float_used=0`). Predictions were frozen at `dce4c01` before any implementation; every predicted value was met (see the comparison below).

Labels follow `AGENT-DISCIPLINE.md`:
- **MEASURED:** checked by integer arithmetic in `strong_end_wasserstein_exact.py`;
- **NAMED:** classical, cited, not re-proved;
- **CONJECTURE.**

## Result

**MEASURED.** For the 4D SU(2) Wilson action, with the geodesic metric on each link, the Kantorovich–Dobrushin coefficient satisfies

  α_W ≤ 3√3·β  for 0 ≤ β ≤ 29/150,

so α_W < 1 exactly when 27β² < 1, i.e. for **β < 1/(3√3) ≈ 0.19245**.

| Route | Mixing threshold | Fundamental activity at the edge |
|---|---|---|
| classical TV, 18β | 1/18 = 0.0556 | 0.0139 |
| rank 0, TV, 9β | 1/9 = 0.1111 | 0.0278 |
| rank 1, TV, exact quarter decimation | 23/125 = 0.184 | 0.0459 |
| **rank 0, Kantorovich, this file** | **1/(3√3) ≈ 0.19245** | **about 0.048** |

| β | bound on α_W (rounded up) | Verdict |
|---|---|---|
| 19/100 | 0.9873 | MEASURED_PASS |
| 24/125 | 0.9977 | MEASURED_PASS |
| 77/400 | 1.0003 | MEASURED_FAIL (the certificate stops; nothing is claimed) |
| 193/1000 | 1.0029 | MEASURED_FAIL |

## Why the metric matters

In total variation, the worst change of a neighbouring link (V′ = −V) moves a staple by 2. The Dobrushin sum pays that factor and also uses √Var. Measured per unit of distance moved, with Lipschitz test functions, the single-link influence is about β/(2√3) per unit, against β/2 for the whole change. That gain is worth a factor of about 1.7 in β.

## Argument

1. **Geometry.** 18 plaquette neighbours per link. Changing a neighbour V → V′ moves one staple by |V − V′| ≤ d_geo(V, V′), because quaternion products are isometries.
2. **Influence.** The single-link law is p(u) ∝ exp(β⟨u, y⟩) on S³, with tilt z = β|y| ∈ [0, 6β]. For a geodesic-1-Lipschitz f, d/dt E[f] = β|d|·Cov(f, ⟨u, e⟩).
3. **Flows.** If −div_p V = g − E g, then Cov(f, g) = E⟨∇f, V⟩ ≤ E|V|.
   - **Parallel direction:** V₁ = C(u₁)∇u₁, the exact zonal solution of (1 − s²)C′ − 3sC + z(1 − s²)C = m(z) − s.
   - **Transverse direction:** V₂ = A(u₁)∇u₂ with A(s) = ∫₀¹ r² e^{−zs(1−r)} dr. It solves sA′ + (3 + zs)A = 1 exactly, so −div_p V₂ = u₂.
   - **Mixed directions:** the cross term vanishes by the symmetry u₂ → −u₂. So K ≤ √max(P, T), with P = E|V₁|² and T = E|V₂|².
4. **Lemma T (MEASURED):** T(z) ≤ 1/12 on [0, 29/25].
   - The series D/12 − N_T has q₀ = 0, no odd terms, q₂ = 23/3456, and every coefficient non-negative through order 40.
   - The tail is bounded by |q_p| ≤ 3^p/(5p!), which is dominated by q₂z².
5. **Lemma P (MEASURED):** P(z) ≤ 1/12 on [0, 29/25].
   - The D-scaled zonal solution is a series of polynomials C̃_k. Solvability holds exactly at every order, and C̃₁ = −s/12.
   - D³/12 − N_P has q₂ = 19/1152 and every coefficient non-negative through order 40.
   - The tail comes from Cauchy's estimate on |z| = 12, using |C̃| ≤ κ e^{2R}(|D| + |D₁|) with κ ≤ 1. The bound κ ≤ 1 is proved in the file, using (π/4)² < (8/9)³.
6. So K ≤ 1/(2√3) on the whole tilt range, and α_W ≤ 18β/(2√3) = 3√3β.

**Consequences (NAMED).**
- Dobrushin's uniqueness theorem in its Kantorovich form, for a metric on the single-spin space (Dobrushin 1970), gives a unique Gibbs measure. The influence of distant boundary conditions on Lipschitz observables decays exponentially, uniformly in volume.
- The transfer-gap statement then follows the same reflection-positivity route as V1. It is NAMED, not re-proved here.

## Predictions against results

| Frozen at `dce4c01` | Measured |
|---|---|
| P ≈ 1/12 − 0.0164 z² | q₂ = 19/1152 = 0.01649 |
| T ≈ 1/12 − 0.0066 z² | q₂ = 23/3456 = 0.00666 |
| Both lemmas hold on [0, 2/√3], with equality only at z = 0 | proved on [0, 29/25] ⊇ [0, 2/√3]; all coefficients through order 40 non-negative |
| α ≤ 3√3β, threshold 1/(3√3) | exactly that |
| 19/100 and 24/125 PASS, 193/1000 FAIL | exactly that (77/400 added: FAIL) |

**Untrusted floating-point cross-check (outside this repository).** Direct quadrature gives P(0.6) = 0.077678 and T(0.6) = 0.080998. The exact series reproduce both to six digits. The sharp parallel value K_par(0) = 8/(9π) ≈ 0.28294 (exact sup, not L²) suggests a sharper threshold π/16 ≈ 0.19635. That is a CONJECTURE and is not certified here.

## Scope and next gates

- Wilson action, rank 0. Blocked actions, ranks 2–40 of the finite board and the continuum mass gap are OPEN.
- **Next:** the same Kantorovich influence for the rank-1 decimated law. The CONJECTURE is a threshold above 0.22.
