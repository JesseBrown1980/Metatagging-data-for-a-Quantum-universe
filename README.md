# Metatagging Data for a Quantum Universe

![Quantum Universe Banner](entangled.png)

This repository explores metadata-driven frameworks for conceptualizing and interacting with quantum phenomena. Drawing inspiration from both classical 3D vector space tagging and advanced quantum theories, this project aims to bridge the gap between physics, computation, and metadata engineering.

## Current status (29 December 2026)

**Checked homogeneous SU(2) range: 0 < β ≤ 93/100 on even cubic slices, at fixed lattice spacing.** The owner moved it there on 29 December 2026 on his own check of Reviews 82 and 132 ([what this means](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/blob/main/docs/PROOF_OBLIGATIONS.md)); there is no outside review. β ≤ 17/50 (0.34) stays the range for the other statements of [Review 72](docs/STRONG-END-REVIEW72.md). The continuum mass gap remains **OPEN**.

[Review 126](docs/REVIEW126.md) withdraws two thresholds from Review 110. [Review 127](docs/REVIEW127.md) bounds the error in the entire weight after one blocking step. A relative error bound for the 16 representations used in the earlier calculation remains open.

Labels follow [AGENT-DISCIPLINE.md](AGENT-DISCIPLINE.md): **MEASURED** means checked by the named integer-only script and by CI; **NAMED** means a classical theorem cited, not re-proved; **OPEN** means not established.

| Module | What it establishes | Status |
|---|---|---|
| [`frame_matrix_exact.py`](frame_matrix_exact.py) | Stable particle IDs, canonical pixel records, SHA-256 frame commitments, deterministic frames and their exact inverse | MEASURED |
| [`frame_operator_gauge_exact.py`](frame_operator_gauge_exact.py) | The 729-state frame step is a permutation, det(zI - T) = (z-1)^27 (z^3-1)^234, so it is **not** a positive transfer operator; exact Z2 gauge projector and Wilson moments for a chosen toy kernel | MEASURED |
| [`wilson_frame_exact.py`](wilson_frame_exact.py) | Wilson frame V1: the frame operator derived from the SU(2) Wilson action (one-link eigenvalues I_(r+1)/I_1, positive), a rigorous window e^(-48 beta) kappa_1^2 <= lambda_1/lambda_0 <= e^(24 beta) kappa_1^2 on the spatial 2^3 torus, consistent with the proved strong-end bounds, and no preferred time axis ([note](docs/WILSON-FRAME-V1.md)). Prospective predictions W1-W7 frozen first | MEASURED_PASS; continuum OPEN |
| [`review75/transfer75.py`](review75/transfer75.py), [`review75/join75.py`](review75/join75.py) | Review 75, **homogeneous action**: pointwise curvature is exactly 2 - 16 beta in one direction at the all-negative field; a sharper window for lambda_1/lambda_0 on one 2^3 spatial torus (0.005369 to 0.037444 at beta = 17/50, informative through 11/20); an isolated two-cube covariance at 5/2 ([note](docs/REVIEW75.md)). Post-exploration replay against outputs frozen first | MEASURED_PASS; written proof; continuum OPEN |
| [`review75/periodic75.py`](review75/periodic75.py), [`review75/physical75.py`](review75/physical75.py) | Review 75, **special periodic model, not homogeneous Yang-Mills**: beta = 5/2 on 246 of 486 plaquettes per 3^4 cell and 1/5000 on the other 240; nine integer row certificates, 147,258 physical rows, 0 mismatches ([note](docs/REVIEW75.md)) | MEASURED_PASS; written proof; no change to the homogeneous record 17/50 |
| [`review76/cells76.py`](review76/cells76.py), [`review76/physical76.py`](review76/physical76.py) | Review 76, **special periodic models A and B, not homogeneous Yang-Mills**: closed 4D cells of strong plaquettes, weak coupling 1/1600 and 1/3500; 834,912 physical rows, 0 mismatches ([note](docs/REVIEW76.md)). Post-exploration replay against outputs frozen first | MEASURED_PASS; written proof; no change to the homogeneous record 17/50 |
| [`review76/wall76.py`](review76/wall76.py) | Review 76, **local diagnostic**: one wall between two 3x3 panels, 27 links integrated; at beta = 5/2 an aligned exterior gives contrast above 0.5187 at the junction and a cancelling one below 0.00002 ([note](docs/REVIEW76.md)) | MEASURED_PASS; one prescribed geometry |
| [`strong_end_dobrushin_exact.py`](strong_end_dobrushin_exact.py) | 4D SU(2) Wilson lattice gauge theory: Dobrushin coefficient alpha <= 9*beta for 0 <= beta <= 1/3, so mixing for beta < 1/9 (classical bound: 1/18); certified character tails | MEASURED |
| [`strong_end_decimation_exact.py`](strong_end_decimation_exact.py) | Rank 1: a 2-periodic quarter of the links meets every plaquette exactly once and is integrated out exactly (2 I1(beta r)/(beta r)); the remaining links then satisfy alpha_R <= ((75/4)beta^2 + (693/8)beta^4) exp(9 beta^2), so mixing for beta <= 23/125 = 0.184 | MEASURED |
| [`strong_end_wasserstein_exact.py`](strong_end_wasserstein_exact.py) | Rank 0 in Kantorovich (Wasserstein) form with the geodesic metric: explicit flows bound the single-link influence by beta/(2*sqrt(3)) per unit distance, so alpha_W <= 3*sqrt(3)*beta and mixing for beta < 1/(3*sqrt(3)) ≈ 0.19245, above rank 1 without any decimation ([V1](docs/STRONG-END-WASSERSTEIN-V1.md)) | MEASURED |
| [`strong_end_wasserstein_r1_exact.py`](strong_end_wasserstein_r1_exact.py) | Rank 1 in Kantorovich form: after the exact quarter decimation, alpha_R <= sqrt(3) t (25/4 - 5t/8) exp(25t^2/16), t = beta^2, so mixing for beta <= 3033/10000 ([R1](docs/STRONG-END-WASSERSTEIN-R1.md)); the Poincare inequality at every tilt and the covariance steps are a written proof with their identities checked exactly | MEASURED (arithmetic, series, geometry); written proof for the analysis |
| [`strong_end_heat_bath_r1_exact.py`](strong_end_heat_bath_r1_exact.py) | Retained heat bath after the decimation: integrated gradient energy with paired (Young) estimates, A(beta) = sqrt(3) t (25/4 - 7t/2) exp(25t^2/16) < 1 at beta = 31/100; stochastic gaps > 63/50000 (retained) and > 1/600001 (all links) ([HB-R1](docs/STRONG-END-HEAT-BATH-R1.md)). Dynamics gaps, not the transfer gap | MEASURED (constants, identities, verdicts); written proof for eq. (6) and the lift |
| [`ym4_rank2.py`](ym4_rank2.py) | Rank 2: a second periodic set of 10 links per 64 sites is integrated out exactly, keeping the six-factor coupling (order t^2); 182 positive integer weights give a weighted comparison below 997/1000 at beta = 13/40; conditional heat-bath gap > 1/410400901 (all links) ([R2](docs/STRONG-END-RANK2.md)). Post-exploration replay of an outside checker kept byte for byte; 13/40 was chosen after exploration. Dynamics gap, not the transfer gap | MEASURED (geometry, census, constants, weighted rows); written proof for the analysis, read by the user and by an AI reviewer |
| [`ym4_followup69.py`](ym4_followup69.py), [`ym4_projection_lift.py`](ym4_projection_lift.py), [`check69.py`](check69.py) | Review 69 follow-up: individual density costs per row extend the rank-2 comparison to beta = 163/500 (weighted max 0.998187; the uniform-cost matrix is obstructed there), and a conditional-variance lift replaces the exponential star costs: conditional heat-bath gap > 1/274 at 13/40 and > 1/1351 at 163/500 (all links). Five maximum third cuts cannot extend the interval with existing costs. Single-link curvature tail < 1/169 ([R69](docs/STRONG-END-REVIEW69.md)). Post-exploration replay; outside checkers kept byte for byte. Dynamics gap, not the transfer gap | MEASURED (census, endpoint scalars, matrices, lift arithmetic, curvature polynomial); written proof for the analysis, AI-read only |
| [`ym4_rank3.py`](ym4_rank3.py) | Rank 3: four more links per 64 sites integrated out directly; Haar rotation removes 18,000 same-branch charges and conditional averaging keeps cancellations in 948 contact costs; weighted comparison below 1 up to beta = 1/3 (0.994661); conditional heat-bath gap > 1/47 at 13/40 and > 1/522 at 1/3 (all links) ([R3](docs/STRONG-END-RANK3.md)). Post-exploration replay; outside checker kept byte for byte. Dynamics gap, not the transfer gap | MEASURED (census, cuts, rotation and contact counts, endpoint scalars, marginal matrices, lifts, ablations); written proof for the analysis, AI-read only |
| [`ym4_range71.py`](ym4_range71.py), [`ym4_bridge72.py`](ym4_bridge72.py), [`compare72.py`](compare72.py), [`spacetime72.py`](spacetime72.py) | Review 72: revised comparison (one normalization for six branches, signed far score F = 1/4 - t/160, density cost Gamma_i) passes at beta = 17/50 (0.998257728); conditional heat-bath gap > 1/1648 at 17/50 and > 1/32 at 13/40; signed-time weights give a lattice transfer bound m_lat >= log z (> 2/21 at 17/50, > 2/3 at 13/40) at fixed spacing, uniform in spatial volume ([R72](docs/STRONG-END-REVIEW72.md)). Independent orbit construction matches exactly. Post-exploration replay; reviewed by the user (22 Dec) and an AI reviewer; no external review | MEASURED (matrices, cross-checks, 182,272 physical rows); written proof for the analysis; continuum OPEN |
| [`verify_page6.py`](verify_page6.py), [`ym4_range72_corrected.py`](ym4_range72_corrected.py) | Review 72 corrected edition ([PDF](docs/YM4-comparison72-corrected.pdf)): page 6 remainder coefficient 150 (not 125); variance budget 0.0051240 < 0.0052 at 17/50; only the four variance ceilings change; all matrices, weights and transfer floors unchanged ([R72](docs/STRONG-END-REVIEW72.md#known-slip-corrected)). Post-exploration replay against targets frozen first | MEASURED; written proof; continuum OPEN |
| [`review82/half82.py`](review82/half82.py), [`review82/recon82.py`](review82/recon82.py) | Review 82, **homogeneous action, PROOF CANDIDATE**: one box number, bounded on a single 2x2x2x2 torus, gives lambda_1 <= 0.835 lambda_0 (gap >= 0.18 per step) for 0 < beta <= 1/2 on every periodic cubic slice of even side >= 4 ([note with full proof](docs/REVIEW82.md)). Separate integer code reproduces the number. Post-exploration replay against outputs frozen first | MEASURED_PASS (all numbers); WRITTEN PROOF by an AI, re-derived by a second AI reviewer; no owner read, no external review; the checked endpoint stays 17/50 |
| [`review85/reach85.py`](review85/reach85.py), [`review85/recon85.py`](review85/recon85.py) | Review 85, **homogeneous action, PROOF CANDIDATE**, continues Review 82: lambda_1 <= 0.835 lambda_0 for 1/2 <= beta <= 14/25 and lambda_1 <= 0.91 lambda_0 (gap >= 0.094 per step) for 14/25 <= beta <= 57/100, on every periodic cubic slice of even side >= 4 ([note with full proof](docs/REVIEW85.md)). New: a lower bound of the large box from small free boxes. Separate integer code reproduces the numbers. Post-exploration replay against outputs frozen first | MEASURED_PASS (all numbers); WRITTEN PROOF by an AI, re-derived by a second AI reviewer, read by the repository owner; no external review; the checked endpoint stays 17/50 |
| [`review88/reach88.py`](review88/reach88.py), [`review88/recon88.py`](review88/recon88.py) | Review 88, **homogeneous action, PROOF CANDIDATE**, continues Reviews 82 and 85: lambda_1 <= 0.835 lambda_0 for 14/25 <= beta <= 16/25 and lambda_1 <= 0.91 lambda_0 for 16/25 <= beta <= 13/20, on every periodic cubic slice of even side >= 4 ([note with full proof](docs/REVIEW88.md)). New: every matrix element between the lowest states is bounded on its own, and the kernel bound is restricted to one charge. Separate integer code reproduces the numbers. Post-exploration replay against outputs frozen first | MEASURED_PASS (all numbers); WRITTEN PROOF by an AI, re-derived by the same AI only; no second reviewer, no owner read, no external review; the checked endpoint stays 17/50 |
| [`review90/`](review90), [`review91/`](review91), [`review93/`](review93) | Reviews 90, 91 and 93, **homogeneous action, PROOF CANDIDATES**, continuing Reviews 82, 85 and 88: lambda_1 <= 0.835 lambda_0 up to beta = 27/40 and for 17/25 <= beta <= 73/100, and lambda_1 <= 0.91 lambda_0 up to beta = 59/80 = 0.7375, on every periodic cubic slice of even side >= 4 ([R90](docs/REVIEW90.md), [R91](docs/REVIEW91.md), [R93](docs/REVIEW93.md)). New in turn: a surface bound, the periodic directions opened one at a time, and averages instead of largest values in the remainders | MEASURED_PASS; WRITTEN PROOF by an AI; R93 read by the repository owner, the others checked by their AI author only; no external review; the checked endpoint stays 17/50 |
| [`review94/`](review94) … [`review100/`](review100) | Reviews 94 to 100, **the landing step and two corrections**: blocking carries the box number to a lattice with 4 sites per side without loss, and a criterion bounds it there (R94, CONDITIONAL); the polynomial cores of the earlier lemmas are certified (R95); the matrix laws around them are checked on 4664 instances, three of six on instances only (R96), and then **three are proved outright** (R98); the exact cost of the landing step is one arithmetic-to-geometric mean gap (R97). **Two corrections:** R99 withdraws the landing reading of R97, and R100 withdraws R99's over-correction and shows the procedure returns the fitted model's box number exactly ([R94](docs/REVIEW94.md) … [R100](docs/REVIEW100.md)) | MEASURED_PASS; written proofs; R94 CONDITIONAL and no node may depend on it; continuum OPEN |
| [Reviews 101](docs/REVIEW101.md)–[110](docs/REVIEW110.md) | [Review 104](docs/REVIEW104.md) withdraws the quadratic-form claim in Corollary H2. The two-sided eigenvalue comparison survives. Reviews 105–110 estimate the error by excitation level and compute the leading blocked coefficients. Use the corrections below for the volume dependence and the disk coefficients. | Conditional estimates |
| [111](docs/REVIEW111.md), [112](docs/REVIEW112.md) | Side-three blocking uses `b = β/2` in `exp(b Tr U)`. At Wilson β = 2.3, the corrected first-level suppression is about 0.959. It still exceeds the required bound. | Coupling convention corrected |
| [113](docs/REVIEW113.md), [114](docs/REVIEW114.md), [115](docs/REVIEW115.md), [116](docs/REVIEW116.md), [117](docs/REVIEW117.md) | The audit found controls that already fired on valid inputs, checks insensitive to changes, and discrepancies in recorded outputs. With Review 114’s comparison ratio, the reference box number allowed by Theorem J is at most `7957/10⁶`. The standalone box criterion allows `359/10000`. | Separate the two thresholds |
| [118](docs/REVIEW118.md), [119](docs/REVIEW119.md), [120](docs/REVIEW120.md), [121](docs/REVIEW121.md), [122](docs/REVIEW122.md) | At the model ratio `1/439`, levels 0–5 can be separated and higher levels bounded together. Review 119 checks 120 applications of the level argument. Review 121 accounts for seven audit findings. Review 122 gives a factor of 52 for Review 106’s levels 0–3 and checks the coefficient inequality through `a + b = 192`. | Finite checks. The budget still depends on volume. |
| [123](docs/REVIEW123.md), [124](docs/REVIEW124.md), [125](docs/REVIEW125.md) | The per-excitation method admits smaller Wilson couplings as the slice grows. Review 124 withdraws the suggestion that blocking bridges the gap between the two methods. Review 125 independently re-derives four parts of the box argument in Reviews 82 and 85. | No extension of the checked range |
| [126](docs/REVIEW126.md) | For a disk of area `A` and representation dimension `d = n + 1`, the leading coefficient is `ρ_n^A / d^(A−1)`. The exponents for 2×2 and 3×3 are 3 and 8. Starting from `ρ = 1/55`, Review 110’s one-step `10⁻⁸` and two-step `10⁻³³` thresholds are **withdrawn**. | The replacements `10⁻⁷` and `10⁻³²` are **conditional** on remainder estimates. |
| [127](docs/REVIEW127.md) | For straight blocking with side 2 or 3 and β ≤ 1/15, Theorem S bounds the whole blocked weight relative to the product of disk densities. All four box bounds are below `359/10000`. Theorem N rules out the proposed uniform relative bound over all representations. | Written proof with integer checks. The 16-representation case remains **OPEN**. |
| Consequences of alpha < 1 | Unique infinite-volume Gibbs measure, volume-uniform decay of correlations, transfer gap >= -log(9*beta) per lattice unit (rank 0) or -log(alpha_R)/2 (rank 1) | NAMED (Dobrushin, Foellmer, reflection positivity) |
| Blocked effective actions | Reaching strong coupling from fine lattices and controlling the error over successive blocking steps remain unresolved. Review 127 covers one step in the strong-coupling range. | OPEN |
| Strong-to-weak crossover and the continuum mass gap | The fixed-physical-size box inequality at every sufficiently small spacing remains a hypothesis of [Review 89](docs/REVIEW89.md). | OPEN |

### Related results in the [4D Yang–Mills repository](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof)

| Result | Scope on 29 December 2026 |
|---|---|
| [Review 128](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/blob/main/docs/certificate-atlas/NOTE-YM4-COULOMB-LOCALITY-20261227.md), [129](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/blob/main/docs/certificate-atlas/NOTE-YM4-UNIFORM-FLOOR-R129-20261227.md) and [130](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/blob/main/docs/certificate-atlas/NOTE-YM4-ANGLE-ONE-NINETIETH-R130-20261228.md) | Merged. For constrained stationary backgrounds on the block-local Coulomb slice, `H_aug ⪰ (2/5) H_ref` through fine plaquette angle 1/90. These are angle restrictions, distinct from the Wilson coupling β. |
| [**Review 131**](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/blob/main/docs/certificate-atlas/NOTE-YM4-ANGLE-ONE-FORTIETH-R131-20261228.md) · [PR #354](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/pull/354) | Written proof with an integer certificate: `H_aug ⪰ (1/10) H_ref` through angle 1/40 under the same conditions. A separate AI agent read it and found one false estimate, which is repaired; no human review. The 1/30 target remains open. |
| [**Review 132**](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/blob/main/docs/certificate-atlas/NOTE-YM4-BOX-R132-20261228.md) · [PR #353](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/pull/353), repaired in [#355](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/pull/355) | **Proof candidate for 0 < β ≤ 93/100**, homogeneous Wilson action, every periodic cubic slice of even side ≥ 4, fixed spacing, integers only: `λ₁/λ₀ ≤ 0.835` for β ≤ 0.92 and `≤ 0.95` for 0.92 ≤ β ≤ 0.93. Atlas node YM4-BOX-R132. Written by an AI. A second AI of the same kind found two errors in the cut of the labels; both are repaired, and the ranges are unchanged. The owner checked the repaired version and moved the checked range to β ≤ 93/100. No outside review. |

### Run the local checks

These commands use the Python 3 standard library. The linked 4D results have their own tests in that repository.

    python3 -B -m unittest discover -s tests -v
    python3 -B frame_operator_gauge_exact.py
    python3 -B strong_end_dobrushin_exact.py
    python3 -B strong_end_decimation_exact.py
    python3 -B strong_end_wasserstein_exact.py
    python3 -B strong_end_wasserstein_r1_exact.py
    python3 -B strong_end_heat_bath_r1_exact.py

### The finite-universe board

A frame-by-frame universe carries a mass gap only through a **positive** transfer operator built from a lattice action: the reversible software frame step has every eigenvalue on the unit circle, so nothing in it decays. The research plan therefore works backwards from the strong-coupling end, where clustering can be certified in integers, toward finer frames:

1. **Done (rank 0):** exact strong-end certificate for the Wilson action (beta < 1/9; classical 1/18).
2. **Done (rank 1):** exact quarter decimation, then Dobrushin for the remaining links (beta <= 23/125 = 0.184; activity u = 0.0459).
3. **Done (S1, rank 0 in Kantorovich form):** geodesic Wasserstein influence, alpha_W <= 3*sqrt(3)*beta, mixing for beta < 1/(3*sqrt(3)) ≈ 0.19245 (activity u = 0.048).
4. **Done (S1 at rank 1):** Kantorovich influence for the decimated law, mixing for beta <= 3033/10000 (activity u = 0.0755); the analytic steps are a written proof awaiting independent human review.
5. **Done (rank 2):** a second exact decimation; Wilson mixing for beta <= 13/40 (PR #20).
6. **Done (Review 69):** individual density costs and a conditional-variance lift; beta <= 163/500, heat-bath gap > 1/274 at 13/40 (PR #21).
7. **Done (rank 3):** a direct third elimination; beta <= 1/3, heat-bath gap > 1/47 at 13/40 (PR #22).
8. **Done (Review 72):** revised comparison; **beta <= 17/50 = 0.34**, heat-bath gap > 1/1648 there. A signed-time comparison gives the lattice transfer bound m_lat >= log z per frame: > 2/21 at 17/50 and > 2/3 at 13/40, uniform in spatial volume, at fixed spacing (PR #23; corrected page 6 in PR #24).
9. **Candidate (Review 82, 23 December):** a one-box (purity) criterion in four dimensions: if e(2) = 2 log Z(2;4,4,4) - log Z(4;4,4,4) is small enough, every larger even cubic slice has a gap. Estimates on one 2x2x2x2 torus give this for **0 < beta <= 1/2** ([full proof](docs/REVIEW82.md)). AI-reviewed only, so item 8 stays the checked endpoint. The criterion itself is not new: earlier versions are cited in the note.
   **Continued (Review 85, 23 December):** a lower bound for Z(4;4,4,4) from small free boxes and sharper estimates on the small torus extend this to **beta <= 57/100** ([full proof](docs/REVIEW85.md)): the same rate up to 14/25, then lambda_1 <= 0.91 lambda_0. Read by the repository owner; no external review; item 8 stays the checked endpoint.
   **Continued (Review 88, 23 December):** explicit matrix elements between the lowest states of the 2x2x2 slice extend this to **beta <= 13/20** ([full proof](docs/REVIEW88.md)): lambda_1 <= 0.835 lambda_0 up to 16/25, then 0.91. Self-checked by its author only; item 8 stays the checked endpoint.
   **Continued (Review 90, 23 December):** a better lower bound for one torus extends this to **beta <= 33/50** ([full proof](docs/REVIEW90.md)): lambda_1 <= 0.835 lambda_0 up to 13/20, then 0.91. Self-checked by its author only; item 8 stays the checked endpoint.
   **Continued (Review 91, 24 December):** opening the directions of the small torus one at a time extends this to **beta <= 17/25** ([full proof](docs/REVIEW91.md)): lambda_1 <= 0.835 lambda_0 up to 27/40, then 0.91. Self-checked by its author only; item 8 stays the checked endpoint.
   **Continued (Review 93, 24 December):** averages instead of largest values in the remainders extend this to **beta <= 59/80** ([full proof](docs/REVIEW93.md)): lambda_1 <= 0.835 lambda_0 for 17/25 <= beta <= 73/100, then 0.91. Self-checked by its author and reviewed by the repository owner, as he reports; item 8 stays the checked endpoint. **Next:** the box inequality at small spacing (Review 89), and a documented independent review of Reviews 88 to 93. A larger range at fixed spacing does not bring the continuum closer.
   **Conditional (Review 89, 23 December):** if one box of fixed physical size l keeps e <= 1/25 at all small spacings, every continuum limit has a unique vacuum and a mass gap of at least 1/(5l) ([note](docs/REVIEW89.md)). **The hypothesis is OPEN.** Similar reductions exist elsewhere and are cited there. Review 92 (24 December) reads the source of the outside existence proof and states what the note gives for that theory (section 8 of the note; still conditional).
   [Review 94](docs/REVIEW94.md) shows that exact blocking preserves the box number. A fitted coupling alone leaves the error of the blocked action uncontrolled. [Review 100](docs/REVIEW100.md) explains the limitation of the fit, and [Review 127](docs/REVIEW127.md) gives a one-step bound at strong coupling. The small-spacing hypothesis remains **OPEN**.
   **Supporting (Review 95, 24 December):** [integer certificates](docs/REVIEW95.md) for the polynomial cores of the inequalities that item 9 rests on: Lemmas 1, 2 and 3 of Review 82, Lemma 4 of Review 89 and the sum in its Theorem A. They cover those cores only, not the reductions to them and not any other estimate in the chain.
   [Review 96](docs/REVIEW96.md) tested six matrix laws on integer examples. [Review 98](docs/REVIEW98.md) supplies proofs for the three then supported only by examples. Its trace convexity argument covers an even first exponent.
10. **Done (frame loop):** the [Wilson frame](docs/WILSON-FRAME-V1.md) replaces the chosen toy kernel with the transfer the Wilson action defines. Its one-link eigenvalues are I_(r+1)/I_1, all positive. On the spatial 2^3 torus, a rigorous window for the first spectral ratio is consistent with the proved bounds 9 beta and 18 beta. No axis is preferred as time (384 signed axis permutations).
11. **Done (Review 75, homogeneous part):** everywhere-positive curvature is ruled out for beta > 1/8 (quotient 2 - 16 beta at one explicit field), and the 2^3-torus window is sharpened to 0.005369 < lambda_1/lambda_0 < 0.037444 at beta = 17/50 ([note](docs/REVIEW75.md)). The volume-uniform record stays at 17/50.

The [4D atlas](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/blob/main/docs/certificate-atlas/README.md) records the results in items 1–8. The owner reports reading rank 2 and Reviews 72, 85, 93 and 127. The owner also reports that a friend read Reviews 88–90. No written external review is on file.

### How to compare the ranges

The [4D comparison note](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/blob/main/docs/NOTE-OUTSIDE-RESULTS-AND-MEASUREMENTS-20261223.md) lists other fixed-spacing claims. Boundary conditions and allowed volumes matter. H. T. Rajabu’s [periodic result](https://zenodo.org/records/25503120) claims β ≤ 0.8123 for untwisted tori with all four periods even and at least 1012. His [free-state supplement](https://zenodo.org/records/25434121) claims 0 < β ≤ 0.81379 for an infinite-volume state constructed with free boundaries. These are the author’s claims. The repository [arhancanli/yang-mills-mass-gap](https://github.com/arhancanli/yang-mills-mass-gap) claims 0 < β ≤ 0.91 on periodic slices with all sides at least 4. On 29 December 2026 the 0.93 of Review 132 is the largest explicit range we know of; texts that claim every coupling at once are not counted. None of these results has been refereed, so this repository claims neither priority nor a record.

### Special periodic models (a separate line, not homogeneous Yang-Mills)

These models put a large coupling on some plaquettes and a tiny one on the rest. They test the block-integration machinery. They do not move the homogeneous record.

| Model | Large coupling | Small coupling | Bound (fixed spacing) | Status |
|---|---|---|---|---|
| [Review 75](docs/REVIEW75.md), period 3 | 5/2 on 246 of 486 plaquettes per 3^4 cell | 1/5000 | m >= log(3/2)/3 > 2/15 | integer rows MEASURED_PASS; analysis WRITTEN PROOF, AI-audited, no external review |
| [Review 76](docs/REVIEW76.md) model A, period 6 | 5/2 on 4,096 of 7,776 plaquettes per 6^4 period | 1/1600 | m >= log(3/2)/3 > 2/15 | same |
| [Review 76](docs/REVIEW76.md) model B, period 6 | 5/2 on 4,256 of 7,776 plaquettes per 6^4 period | 1/3500 | m >= log(3/2)/3 > 2/15 | same |

## Metatag v3: a particle that keeps its life (29 December 2026)

[Metatag v3](metatag_v3/README.md) joins the tags to an exact quantum engine. Every particle has a birth name that never changes and a chain of PIDs, one per frame,
each pointing to the one before. The engine carries the state of the whole world in whole numbers. The world can be rebuilt from the tags alone.

- Eleven predictions were [committed before the programs](metatag_v3/PREDICTIONS.md); all eleven held. Three different methods agree on every value.
- A full memory kept **outside** the world changes nothing. One note about the way kept **inside** the world changes the result from 0 to 1/2.
- Tags fixed at birth reach at most 2 in the Bell test. The engine reaches 2√2, as quantum mechanics says.

This is textbook quantum mechanics on small worlds (2 to 7 particles). It is not a gauge theory and says nothing about the mass gap. One AI author, no second reader yet.

## Exact finite frame and gauge reference (21 November 2026)

The [Frame Matrix V1](frame_matrix_exact.py) engine assigns stable particle IDs, canonical pixel records and SHA-256 frame commitments. Its [specification](docs/FRAME-MATRIX-EXACT-V1.md) and tests verify deterministic finite transitions and their exact inverse.

The [Frame Operator and Gauge V2](frame_operator_gauge_exact.py) extension proves the exact 729-state one-particle transition cycle counts, canonical pixel/metatag reconstruction, a four-link Z2 gauge-projector example, and exact Wilson moments for a separately chosen positive two-state transfer. Its [mathematical scope](docs/FRAME-OPERATOR-GAUGE-V1.md), [pre-implementation predictions](docs/FRAME-OPERATOR-GAUGE-V1-PREDICTION.hbp) and [replay receipt](docs/FRAME-OPERATOR-GAUGE-V1-RECEIPT.hbp) are public.

Run the verification with:

    python3 -B -m unittest discover -s tests -p test_frame_matrix_exact.py -v
    python3 -B -m unittest discover -s tests -p test_frame_operator_gauge_exact.py -v
    python3 -B frame_operator_gauge_exact.py

These tests establish finite computational identities in their specified models. The physical four-dimensional SU(2) Wilson transfer, continuum reconstruction and mass gap retain separate OPEN proof requirements.

## Strong-end Dobrushin certificate for 4D SU(2) (20 December 2026)

The [Strong-end Dobrushin V1](strong_end_dobrushin_exact.py) certificate moves from the toy Z2 kernel to the actual continuous SU(2) Wilson action on Z^4. Integer arithmetic proves that the Dobrushin interdependence coefficient satisfies alpha <= 9*beta for 0 <= beta <= 1/3, so alpha < 1 for beta < 1/9 (twice the classical 1/18), and it certifies the character tails. Uniqueness, volume-uniform decay of correlations and the transfer gap then follow from classical theorems that are cited, not re-proved. See the [proof and scope](docs/STRONG-END-DOBRUSHIN-V1.md), the [predictions frozen before implementation](docs/STRONG-END-DOBRUSHIN-V1-PREDICTION.hbp) and the [receipt](docs/STRONG-END-DOBRUSHIN-V1-RECEIPT.hbp).

    python3 -B -m unittest discover -s tests -p test_strong_end_dobrushin_exact.py -v
    python3 -B strong_end_dobrushin_exact.py

This is strong coupling only. Blocked effective actions, the weak-to-strong crossover and the continuum mass gap remain OPEN.

---

#### 🚀 Key Features

- **Meta-Tagging for Quantum Entities**
  Encode metadata for particles, including quantum state, entanglement, and interaction rules.

- **Dynamic 3D Vectorspace Modeling**
  Scalable models integrating metadata at Planck-scale resolution, forming a computational framework for quantum interactions.

- **Unified Theoretical Approach**
  Combine principles of quantum mechanics, general relativity, and computational tagging to simulate a metadata-driven universe.

---

#### 🌌 Expansion of the 3D Vector Space

The 3D vector space expansion framework allows for a detailed and scalable representation of quantum phenomena. This includes:

- **Planck-Scale Representation**: The vector space is divided into units at the Planck scale to capture the smallest physical details of quantum entities.
- **Temporal and Interaction-Driven Expansion**: The vector space evolves dynamically in response to changes in quantum states and interactions over time.
- **Mathematical Modeling**: Employ linear algebra techniques and metadata encoding to represent quantum phenomena computationally.

For more information, refer to the detailed documentation in [3D Vector Space Expansion](3d_vectorspace_expansion.md).

---

#### 📚 Applications

- **Quantum Simulations**
  Simulate particle behavior (e.g., superposition and entanglement) using metadata encoding techniques.

- **Physics-Based AI Systems**
  Build AI systems that interpret and manipulate metadata for dynamic interactions in quantum and classical physics.

- **Game Development & AR/VR**
  Use meta-tagging to enhance interactivity, rendering, and environmental behavior in virtual environments.

---

#### 🛠️ Technology Stack

- **Languages**: Python, JSON
- **Frameworks**: TensorFlow, NumPy
- **Tools**: VS Code, GitHub

---

#### 📝 Examples

1. **Meta-Tagging a Particle**

   ```json
   {
     "ParticleID": "E123",
     "Type": "Electron",
     "QuantumState": {
       "Position": [1.2e-35, -2.3e-35, 3.1e-35],
       "Momentum": [1.6e-27, -2.8e-27, 3.5e-27],
       "Spin": "Up"
     },
     "InteractionRules": {
       "Charge": -1,
       "Mass": 9.11e-31
     }
   }
   ```

2. **Entanglement Metadata**

   ```json
   {
     "EntangledWith": ["Photon123", "Photon456"],
     "SharedState": {
       "Spin": "Opposite",
       "PhaseCorrelation": 1.0
     }
   }
   ```

---

#### 🎯 Objectives

- Define a metadata structure for particles and objects in quantum space.
- Investigate the feasibility of using Planck-scale metadata grids.
- Simulate the universe as a metadata-driven computational system.
- Expand the 3D vector space to accommodate dynamic quantum phenomena, as outlined in [3D Vector Space Expansion](3d_vectorspace_expansion.md).

---

#### 🚀 Getting Started

- **Clone the Repository**
  ```bash
  git clone https://github.com/JesseBrown1980/Metatagging-data-for-a-Quantum-universe.git
  ```

- **Verify the exact modules** (standard library only; nothing to install)
  ```bash
  python3 -B -m unittest discover -s tests -v
  ```

- **Install Dependencies** (only for the original 2024 examples below, which use NumPy floating point and sit outside the exact, verified path)
  ```bash
  pip install -r requirements.txt
  ```

- **Run the Example Simulation**
  ```bash
  python example_simulation.py
  ```

- **Run the Quantum Vector Space Expansion Example**
  ```bash
  python quantum_vector_space.py
  ```

---

#### 🔭 Downstream realization (2026-07-01)

This repository is the physics grounding (frame-based discrete universe, spacetime pixels, metatag-driven expansion) for the downstream Asolaria/Q-PRISM work; three notes close the loop back:

- **Temporal/interaction-driven expansion → per-slice address injection.** `bh_inject_between(a,b)` (Q-PRISM `d523819`) deepens one slice of a 1024-ary Brown–Hilbert address so the gap multiplies by 1024 — a strictly-between addressable midpoint always exists, exactly the entangled **P1–P2** midpoint-vector mechanism in [3D Vector Space Expansion](3d_vectorspace_expansion.md). Expansion is addressing capacity; materializing an expanded slice stays operator-gated (E=0) — the running state is UNVERIFIED until cranked.
- **Spacetime pixels → `pixels_first`.** This repo's Planck-scale grid is the origin of the downstream `pixels_first` convention (CANON).
- **Metatags re-relate with 0 loss.** Downstream level transcodes are bijections (`H(f(X)) = H(X)`; no compression below entropy is ever claimed). MEASURED for the 256↔1024 rung only (Q-PRISM `53023b6`: 5 bytes ⇄ 4 symbols at lcm(8,10)=40 bits, sha256-identical round-trip); the wider 43+ level ladder is CANON frame, and unproven rungs stay UNVERIFIED.

---

#### 🤝 Contributing

Contributions are welcome! Please fork the repository, make your changes, and submit a pull request.

For major changes, please open an issue first to discuss what you would like to change.

---

#### 📄 License

This project is licensed under the MIT License. See the LICENSE file for details.

---

#### Public SH pre-light reproduction receipt

The public, attack-verifiable Liris observation package is available at
[LIRIS-SH-PRELIGHT-QUANTUM-RECEIPT](https://github.com/JesseBrown1980/LIRIS-SH-PRELIGHT-QUANTUM-RECEIPT).
Its pointer is sealed in
[the public HBP pointer](docs/LIRIS-SH-PRELIGHT-PUBLIC-POINTER-2026-08-04.hbp).
The frozen-stage shadow-key intervention is `OPERATOR_OBSERVED | LIRIS_MEASURED_REPEATED`:
one shadow-key change produced an instant play-freeze change with `LIGHT_ARRIVAL_GATE=0`.
Numeric timestamps, uncertainty, trial count, and independent external validation remain
explicitly unsealed as additive evidence gates.
