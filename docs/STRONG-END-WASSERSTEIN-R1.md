# Strong-end Wasserstein R1: Kantorovich mixing after one exact quarter decimation

Date: 2026-12-21. Integer arithmetic only (`float_used=0`). Predictions were frozen at `1c976b1` before any implementation, and every predicted value was met.

**Provenance.** The derivation comes from two outside AI reviews the user forwarded on 21 December (the 7-page and 9-page "YM4 Wasserstein" PDFs). I re-derived its analytic steps by hand. This file checks every finite ingredient exactly. No external human review is recorded.

Labels follow `AGENT-DISCIPLINE.md`:
- **MEASURED:** checked in integers by `strong_end_wasserstein_r1_exact.py`;
- **WRITTEN PROOF:** analysis written out and checked by reading, not formalized;
- **NAMED:** classical, cited;
- **CONJECTURE.**

## Result

For the 4D SU(2) Wilson action with 0 ≤ β ≤ 1/3, after integrating out the quarter cover of [Decimation V1](STRONG-END-DECIMATION-V1.md), the geodesic Kantorovich–Dobrushin row sum on retained links satisfies

  α_R ≤ √3·t·e^u·(25/4 − 373t/576) ≤ M(β) = √3·t·(25/4 − 5t/8)·e^u,  with t = β² and u = 25t²/16.

M increases on [0, 1/3], so **α_R < 1 for β ≤ 3033/10000 = 0.3033**. At that edge the fundamental activity is u = 0.0755.

| β | Bound on M² (upper bounds rounded up) | Verdict |
|---|---|---|
| 23/125 | ≤ 0.1339 | MEASURED_PASS |
| 3/10 | ≤ 0.9563 (M < 0.97789) | MEASURED_PASS |
| 3033/10000 | ≤ 0.999782 | MEASURED_PASS |
| 3034/10000 | ≥ 1.000772 | MEASURED_FAIL. Only the majorant fails; nothing is claimed about mixing there. |

**The strong end so far.**

| Certificate | Mixing threshold | Activity at the edge |
|---|---|---|
| classical | 0.0556 | 0.0139 |
| rank 0, total variation (TV) | 0.1111 | 0.0278 |
| rank 1, TV | 0.184 | 0.0459 |
| rank 0, Kantorovich | 0.19245 | 0.048 |
| **rank 1, Kantorovich** | **0.3033** | **0.0755** |

## The argument and its status

1. **Exact decimation (MEASURED).** Each retained link lies in six factors Z₂(t|Σ staples|²). In each factor, 2 neighbours share its staple and 15 lie in the other five staples. (Imported structure checks.)
2. **Poincaré inequality at every tilt.** Var_ν f ≤ (1/3)·E_ν|∇f|² for ν_h ∝ e^{h·x} on S³ and every h.
   - The proof is two completed squares, ∫w[D v′² + b r z v²] = ∫w D[(v′ + br/5·v)² + b(5−b)r²v²/25] for b = 1, 2, applied to the radial average and to the angular remainder.
   - MEASURED: the 8 polynomial identities behind these steps.
   - WRITTEN PROOF: the integration by parts and boundary terms. I re-derived both reductions.
   - Untrusted floating-point check: the gap is ≥ 3 for r from 0 to 8 in angular sectors ℓ = 0–3.
3. **Partition-function series (MEASURED).**
   - The series obeys 4m·Z_m′ = Z_{m+1} and Z_m − Z_{m+1} = s·Z_{m+2}/(4m(m+1)), both to order 60. Z₂ is the Haar normaliser.
   - These give a_m = 1/(2m + s·a_{m+1}) and the following bounds:
     - φ″ ∈ [−1/192, 0];
     - on 0 ≤ s ≤ 4: a ≥ 3/14, a₃ ≥ 2/13, and −a′ ∈ [131/20384, 1/96] ⊂ [1/160, 1/96];
     - 1/4 − a ≥ (4/5)·s/96.
   - Rigorous enclosures of a(0), …, a(4) all lie in [3/14, 1/4].
4. **Linear reference.**
   - Taylor expansion about s₀ = t(1 + B²) gives a tilt with |h| ≤ 15t/2 and a log-weight remainder in [−u, 0] (MEASURED constants).
   - Var_κ ≤ e^u·Var_ν (WRITTEN PROOF).
5. **Per-occurrence bounds.**
   - Near terms: 2 sd ≤ 5/4 − 299t/576. The cubic is increasing, so its value at B = 5 is the maximum.
   - Far terms: 2 sd ≤ 1/4 + 5t/192, using the vertex value 3169/1320 < 5/2.
   - L = 13/24.
   - MEASURED: the constants and extrema. WRITTEN PROOF: the variance splitting.
   - Untrusted Monte Carlo at β = 0.3: the largest sd/bound ratio is 0.955 (near) and 0.981 (far).
6. **Row sum.** 6c·[2(5/4 − 299t/576) + 15(1/4 + 5t/192)] with c = t·e^u/(2√3) gives the displayed bound (MEASURED).
7. **Consequences (NAMED):**
   - Dobrushin uniqueness in Kantorovich form (Dobrushin 1970; Wu 2006, eq. 2.3 and Lemma 4.1) gives exponential decay for Lipschitz observables, uniformly in volume.
   - Conditional independence of the removed links lifts this to the full Wilson measure.

**Second checker (outside, not committed).** The standalone integer checker forwarded with the 9-page review authenticates this prediction file by SHA-256 (`2961feca…`). It passes and rejects all 48 single-entry cover mutations.

## Not in this certificate

The forwarded review also proposes a heat-bath energy comparison: A(β) = √3·t·(25/4 − 7t/2)·e^u < 1 up to β = 31/100, with stochastic gaps of more than 63/50000 on retained links and more than 1/600001 on all links. It was developed after this prediction was frozen. Its key step is the Young pairing in eq. (6) of the 9-page review. It stays a CONJECTURE here until it has been audited separately.

## Scope

Wilson action, one exact decimation step. Ranks 2–40 of the finite board, the crossover to β = 5/2 and the continuum mass gap are OPEN. Independent human review of the written analytic steps is recommended before any promotion.
