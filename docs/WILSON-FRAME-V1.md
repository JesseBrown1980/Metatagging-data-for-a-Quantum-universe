# Wilson frame V1: the frame operator derived from the SU(2) Wilson action

Date: 2026-12-22. Module: [`wilson_frame_exact.py`](../wilson_frame_exact.py). Receipt: [`WILSON-FRAME-V1-RECEIPT.hbp`](WILSON-FRAME-V1-RECEIPT.hbp). Predictions W1–W7 were frozen at `ca966f4` ([prediction](WILSON-FRAME-V1-PREDICTION.hbp)) before the module or its test existed, so they are **prospective**.

## Why

The frame engine (V1/V2) steps frames by a permutation. Every eigenvalue of a permutation lies on the unit circle, so nothing decays and no mass gap can live there; V2 records this as `positive_selfadjoint_transfer=REJECT`. V2 then illustrated gauge transfer with a *chosen* 2×2 kernel, and listed as its first two gates:
1. derive the transfer from a lattice action;
2. extend to the continuous SU(2) Wilson transfer with certified character tails.

This module does both.

## What is computed (MEASURED, integers only)

**One-link frame.** Take a spatial circle of one link with temporal Wilson weight exp(β Tr(UV⁻¹)/2). On gauge-invariant (class) functions, the frame operator is diagonal in characters, with eigenvalues κ_r = I_{r+1}(β)/I₁(β).
- The κ_r are enclosed by rational Bessel series with explicit tails.
- At every β in the grid (1/1000 … 17/50), 1 > κ₁ > κ₂ > κ₃ > κ₄ > 0 and κ₁ < β/4.
- So the derived frame step is a **positive** operator: the vacuum (κ₀ = 1) is strictly separated.

**The 3+1-dimensional frame on the spatial 2³ torus.** This covers 24 links, all 24 spatial plaquettes and the full Gauss projection, with T = B^{1/2} P K P B^{1/2} and e^{−48β} ≤ B ≤ 1 (4D repository, WG03). The geometry is checked exactly:
- all 24 links have distinct endpoints, so a gauge-invariant nonvacuum spin network needs at least two links of spin ≥ ½;
- the 12 two-link winding loops reach κ₁².

Min–max on both bounds for K^{1/2} B K^{1/2}, with λ₀ ≤ 1 and the Jensen floor λ₀ ≥ (E_Haar B^{1/2})² ≥ e^{−24β}, gives a rigorous window for the first spectral ratio:

  e^{−48β} κ₁² ≤ λ₁/λ₀ ≤ e^{24β} κ₁².

| β | Window for λ₁/λ₀ (lower edge rounded down, upper rounded up) | Proved strong-end bound | Verdict |
|---|---|---|---|
| 1/1000 | [5.95·10⁻⁸, 6.41·10⁻⁸] | ≤ 9β = 0.009 (rank 0); ≤ 18β (VOL06) | consistent |
| 1/100 | [3.86·10⁻⁶, 7.95·10⁻⁶] | ≤ 0.09 | consistent |
| 1/18 | [1.33·10⁻⁵, 7.32·10⁻⁴] | ≤ 0.5 | consistent |
| 1/10 | [5.13·10⁻⁶, 6.89·10⁻³] | ≤ 0.9 | consistent; the true ratio is at least 130 times below the bound |
| 11/100 | [3.84·10⁻⁶, 1.06·10⁻²] | ≤ 0.99 | consistent |
| 1/5 | [1.68·10⁻⁷, 0.303] | rank 0 does not apply | window informative |
| 13/40, 1/3, 17/50 | lower edge above 5.8·10⁻¹⁰; upper edge > 1 | the R72 bound needs sides divisible by 8; not claimed on 2³ | window uninformative |

**Verdicts.** The test can fail: it would if the exact lower edge ever exceeded a proved upper bound. It does not. The proved floors are sound but loose by orders of magnitude at small volume. The small-torus window stops carrying information between β = 1/5 and 13/40 (near 0.235, by an untrusted estimate), below the strong-end frontier at 0.34.

| Prediction | Result | Status |
|---|---|---|
| W1: 1 > κ₁ > κ₂ > κ₃ > κ₄ > 0; positive frame | all nine couplings | MEASURED_PASS |
| W2: κ₁ < β/4 | all nine | MEASURED_PASS |
| W3: window; 24 links, distinct endpoints 24/24, 12 winding loops; no contradiction with 9β (β < 1/9) or 18β (β < 1/18) | as predicted | MEASURED_PASS |
| W4: at β = 1/10, upper edge < 9β/100 | 6.89·10⁻³ < 9·10⁻³ | MEASURED_PASS |
| W5: upper edge < 1 up to 1/5; ≥ 1 at 13/40, 1/3, 17/50 | as predicted | MEASURED_PASS |
| W6: Wilson frame positive; permutation frame rejected (witness −1) | as predicted | MEASURED_PASS |
| W7: all 384 signed axis permutations preserve the plaquette set of 2⁴ and 4⁴ | as predicted | MEASURED_PASS |

## No preferred frame axis (WRITTEN PROOF, from W7)

- The 384 signed axis permutations preserve the plaquette set, and reversing a plaquette's orientation does not change Tr U_p (SU(2) traces are real). So the Wilson measure is invariant under every one of them.
- A strong-end construction (decimation sets, types, weights, signed time) is carried by such a symmetry to an equally valid construction with identical matrices.
- Hence every bound proved with axis 3 as time, including m_lat ≥ log z, holds with **any** axis as time, on tori whose periodic sides are divisible by 8.
- This is the lattice remnant of relativity: which axis counts as "time" is a choice of description.

Symmetry does **not** give equal decay along diagonal directions, or a relativistic dispersion E(p)² ≈ m² + p². Those need correlation lengths of many lattice spacings, and at β ≤ 0.34 the correlation length is a fraction of one.

## Scope

- This is the derived Wilson frame step on fixed small lattices, with a rigorous spectral window on one torus.
- It is a consistency test of the strong-end bounds: integer checks plus the WG03 sandwich and the Jensen floor (WRITTEN PROOF).
- The R72 bound is not claimed on the 2³ torus.
- There is no continuum statement. **The continuum mass gap is OPEN.**
