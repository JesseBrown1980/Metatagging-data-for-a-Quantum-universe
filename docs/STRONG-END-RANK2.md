# Strong-end rank 2: a second exact decimation, β ≤ 13/40 (post-exploration replay)

Date: 2026-12-21. The checker uses integer arithmetic only. It is kept byte for byte as forwarded: [`ym4_rank2.py`](../ym4_rank2.py), SHA-256 `8d493539b858d43a3a55765fd1e81943629e8304c16ffdde114391a8caaf127a`.

**Provenance.**
- The construction, the 12-page analysis (YM4-second-decimation.pdf) and the checker come from an outside AI research draft. The user forwarded them on 21 December.
- **The endpoint 13/40 was selected after exploratory calculations.** This is a post-exploration replication, not a prospective prediction.
- The replication targets were frozen at `b34da98`, before the checker was imported here: [targets](STRONG-END-RANK2-REPLAY-TARGETS.md). CI checks that order.

Labels follow `AGENT-DISCIPLINE.md`:
- **MEASURED:** checked in integers by the checker and by CI;
- **WRITTEN PROOF:** analysis checked by reading, not formalised;
- **NAMED:** classical, cited;
- **CONJECTURE / OPEN.**

## Construction

1. **First decimation.** The merged quarter cover removes one link per site, so 64 of the 256 links in each 64-site cell. Every plaquette contains exactly one of them. Integrating it gives a factor Z(t|Σ staples|²), with t = β² and Z(x) = Σ x^k / (4^k k! (k+1)!).
2. **Second decimation.** Ten more link types per cell are removed. Each touches six first factors, and no first factor holds two of them. So they are conditionally independent, and each integral is explicit:

   W = log ∫_{S³} Π_{s=1}^{6} Z(t|p_s + z|²) dσ(z).

   182 link types per cell survive.
3. **What the second integral keeps.** Since ∫Z(t|p+z|²)dσ = Z(t)Z(t|p|²), the interaction between the six factors, R = W − 6 log Z(t) − Σ log Z(t|p_s|²), starts at order t², with leading term (t²/64)Σ_{s<r} p_s·p_r.
4. **Comparison.** The derivative bounds become a 182 × 182 comparison matrix. The checker finds 182 positive integer weights v with Mv < q·v, which bounds the spectral radius of the influence matrix by q.

## Verdicts against the frozen targets

| Target (b34da98) | Replay | Status |
|---|---|---|
| 24 576 plaquettes in the 8⁴ period | 24 576 | MEASURED_PASS |
| 64 + 10 eliminations per 64 sites, 182 surviving types | 64, 10, 182 (60 first factors hit, 4 not) | MEASURED_PASS |
| 198 744 entries rebuilt independently, zero mismatches | 198 744, 0 (count fingerprint `d39223f2…`) | MEASURED_PASS |
| weighted maximum below 997/1000 at β = 13/40 | 209615401896832063715997/210254477561000000000000 ≈ 0.9969605 | MEASURED_PASS |
| equal weights fail | 536136398293/500000000000 ≈ 1.0723 > 1 | MEASURED_PASS |
| six kinds of negative control rejected | missing second link (×10), extra collision, equal weights at 79/250, equal weights at 13/40, one halved weight, endpoint outside the domain | MEASURED_PASS |
| normal and `-O` outputs identical | byte-identical; receipt SHA-256 `2bf3f456…b4b08c3e` | MEASURED_PASS |
| original checker bytes preserved | SHA-256 `8d493539…` | MEASURED_PASS |

There is also a check at β = 79/250: weighted maximum 0.935339 < 0.936.

The [receipt](STRONG-END-RANK2-RECEIPT.hbp) is the checker's output. The [weights receipt](STRONG-END-RANK2-WEIGHTS.hbp) adds the 182 integer weights. Their SHA-256 matches the `weight_sha256` pin, and the test recomputes that pin. Six further mutations of the checker's constants are rejected for the expected reason: the 997 cap, a CUT entry, H, F, the 511/500 tilt cost and C.

## What is checked and what is read

**MEASURED (exact).**
- The geometry, by two independent constructions.
- The S³ moment checks of the joint factor.
- The scalar inequalities as coded: the moment bounds, the cross constant C = 161/10000, the same-variable constant H = 69/1000, the tilt cost 511/500 and the occurrence caps.
- Coefficients rounded upward at scale 10¹².
- The weighted rows.
- The lift arithmetic 1 + 76·18·1000/3 = 456 001 and 1 + 18·50·456 001 = 410 400 901.

**WRITTEN PROOF.** These parts are read, not checked by the program:
- the one-link bounds and the tilted Poincaré inequality (pages 4–5);
- the score estimates (6);
- the hidden-spin comparison (7);
- the same-variable Hessian bound (8);
- the single-link density comparison (9);
- the cost table (10);
- the spatial-mixing and gap lifts (11).

Review so far:
- **The user, Jesse Brown,** read the analysis and did the math (21 December, 18:25 local): "I've personally read the analysis and I agree. I did the math. Holds up."
- **An AI reviewer (Claude) re-derived pages 8 and 9** and the inputs they use from pages 4, 6 and 7, and found no error.
  - An untrusted floating-point check found every constant above the largest value it could find. C and the page 6 constants come within 2–4% of the true values.
  - The audit is recorded as review 68 in the project notes.
  - Page 10's claim that the six cost types cover every coupling, and page 11, were read more lightly by the AI reviewer.
- **No external peer review is recorded.**

**NAMED.** L. Wu, *Poincaré and transportation inequalities for Gibbs measures under the Dobrushin uniqueness condition*, Ann. Probab. 34 (2006), Theorem 2.1. It takes the weighted comparison to the survivor heat-bath gap.

## Consequences (conditional on the written proof)

- Weighted Wasserstein comparison constant below 997/1000 for the twice-reduced specification at 0 ≤ β ≤ 13/40.
- Hence a unique Gibbs measure, with exponential covariance decay for local Lipschitz observables.
- On tori of side divisible by 8, the rate-one-per-link heat bath has gap > 1/410 400 901.
- **These are stochastic dynamics gaps, not the gap of the physical transfer matrix.**

## Scope

This is the Wilson action, with two exact decimations at fixed lattice spacing. Repeated blocking, the transfer-matrix gap, the crossover to weak coupling and the continuum mass gap are OPEN.

Separate open work:
- the improved variance lift;
- a third decimation;
- probability-weighted control of negative-curvature regions.
