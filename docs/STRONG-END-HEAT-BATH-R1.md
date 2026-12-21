# Strong-end heat-bath R1: retained heat-bath gradient energy after one exact decimation

Date: 2026-12-21. Integer arithmetic only (`float_used=0`). Predictions were frozen at `6810271` before this repository's implementation, and every predicted value was met.

**Provenance.** This is part B of the outside AI review the user forwarded on 21 December (YM4-R1-proof.pdf, pages 6–9). It was developed after the Kantorovich prediction `1c976b1` and is kept separate from [Wasserstein R1](STRONG-END-WASSERSTEIN-R1.md). No external human review is recorded.

Labels follow `AGENT-DISCIPLINE.md`:
- **MEASURED:** checked in integers by `strong_end_heat_bath_r1_exact.py`;
- **WRITTEN PROOF:** analysis written out and checked by reading, not formalized;
- **NAMED:** classical, cited;
- **CONJECTURE.**

## Result

For t = β² ≤ 1/10, the weighted gradient energy of the retained rate-one heat bath contracts:

  E_w(P_τ f) ≤ e^{−2γ_w τ}·E_w(f),  with γ_w = 1 − ρ*·A(β) and A(β) = √3·t·(25/4 − 7t/2)·e^{25t²/16}.

| Quantity | Value | Status |
|---|---|---|
| A(31/100)² | = 826795254021414976/828883792299466875 ≤ 0.997481, so A < 0.998740 | MEASURED_PASS |
| A(79/250)² | ≥ 1.074177 (the majorant fails; nothing is claimed) | MEASURED_FAIL |
| retained gap γ (ρ* = 1) | > 63/50000 | MEASURED, given the written proof |
| weighted gap (ρ* = 1001/1000) | > 1/4000 | MEASURED, given the written proof |
| full-link gap, even tori of side ≥ 4 | > 1/600001 (using e^{12β} ≤ 41.33 < 42) | MEASURED, given the written proof |

**These are gaps of the stochastic heat-bath dynamics, not of the physical transfer matrix.** Through the weighted energies they also give volume-uniform covariance decay for the retained specification, and hence uniqueness. That consequence is WRITTEN PROOF.

## What is checked and what is read

**MEASURED (exact).**
- Z₂ obeys s·Z″ + 2Z′ = Z/4 (to order 60).
- The Riccati equation 2s·a′ = 1 − 4a − s·a² and its two derivatives, done symbolically.
- The integrating factor 2(s⁴Z²q)′ = s³Z²(2s·q′ + (8 + 2s·a)q). With 2a + s·a′ ≥ 65/168 and the forcing at most 1/96, this gives 0 ≤ a″ ≤ 1/768.
- cosh(3/4) ≤ 1.295083 < 4/3.
- Haar moments E y₁⁴ = 1/8 and E y₁²y₂² = 1/24. Hence the tilted product L² norm is at most 5/12, or 1/4 for perpendicular directions.
- d = 6/7.
- F ∈ (0.2267, 0.2614) ⊂ (1/5, 3/10), F′ ≥ −1/112, N′ ≥ 51/280, J′ ≥ 183/1120 > 0.
- J(5) ≤ 25/4 − (38425/10752)·t, and 38425/10752 > 7/2.
- The verdicts, the γ bounds, e^{93/25} < 42 and the inverse gap 600001.

**WRITTEN PROOF (re-derived by reading the review).** These are the parts I checked on the first reading:
- Eq. (6): the direct-derivative term is −µ·Var_i(∇_j f) ≤ 0.
- The score term is bounded through (4)–(5), with the conditional Poincaré inequality costing e^u once.
- Young's inequality is applied with H(B_i) and η = F(B_i)/F(5), both independent of x_i, so K_i can be removed inside µ.
- Each incoming far coefficient equals F(5) exactly, so the bound at a link depends only on its own B, and the pair types are reciprocal.
- The bounds N(B) and F(B) themselves.
- The lift to a spectral gap uses the spectral theorem. Covariance decay uses weights ρ*^d.
- The star comparison on even tori costs e^{12β} per star, and each removed link lies in 18 stars.

## Scope

Wilson action, one exact decimation step. A stochastic gap is not the transfer-matrix gap. Ranks 2–40, the crossover to β = 5/2 and the continuum mass gap are OPEN. A formal audit of eq. (6) by an independent reviewer is still needed before any promotion.
