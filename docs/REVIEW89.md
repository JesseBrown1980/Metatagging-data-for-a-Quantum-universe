# Review 89: from one box to the continuum mass gap (CONDITIONAL)

Date: 2026-12-23. Program in [`review89/`](../review89/). Expected outputs were frozen at `73886f3` before the import ([targets](REVIEW90-REPLAY-TARGETS.md)). **Post-exploration replication, not a prospective prediction.**

**Class: CONDITIONAL.** If the box number e(s) is at most 1/25 for one box of fixed physical size ℓ, at all small lattice spacings, then every continuum limit has a unique vacuum and a mass gap of at least 1/(5ℓ).

**The hypothesis is OPEN.** It is the hard part of the problem. This note is not a proof of the mass gap, and it changes no checked result.

| Part | Evidence | Status |
|---|---|---|
| Constants of Theorem A; exact rounds from s = 10, 16, 25 | `bridge89.py`, integers only | MEASURED_PASS |
| Trace estimates in the proof of Theorem B, 2000 integer examples | `tests/test_review90.py` | MEASURED_PASS |
| Theorems A and B, Lemmas 1 to 4 | written proof below | WRITTEN PROOF by one AI, checked by the same AI; no second reviewer |
| Hypothesis H(ℓ) at small spacing | none | OPEN |

**Reading reported by the owner (23 December 2026):** a friend, whom the owner describes as an expert, read Reviews 88, 89 and 90 and found them in order. No name, no field and no written comments were given, so this is recorded as reported and not as an external review.

**The idea is not new.** Several texts of November and December 2026 state reductions of this kind (section 6). Ours follows from Lemmas 1 to 3 of [Review 82](REVIEW82.md) and has explicit constants.

## 1. Setting

SU(2) Wilson theory at coupling β on periodic lattices. Z(t;Σ) = Σᵢλᵢ(Σ)ᵗ with λ₀ > λ₁ ≥ … ≥ 0 is the partition function with time extent t and slice Σ. The box number is

 e(s) = 2 log Z(s;(2s)³) − log Z(2s;(2s)³).

Both terms contain 96s⁴ plaquettes. So a constant added to the action density drops out: e(s) needs no renormalisation and has no unit. That is why it can be asked for at a fixed physical size.

Lemmas 1 to 3 are those of Review 82. Their proofs are repeated in the appendix, so this note does not rest on the numbers of any other review. G(r) = (1+r)²/(1+r²).

- **Lemma 1:** exp D ≤ G(r), r ≤ 1/4 gives R = Σ_{i≥1}(λᵢ/λ₀)ᵗ ≤ r.
- **Lemma 2:** lengthening a transverse side from 2t to 2tq gives exp D ≤ (1+r)^{2q}/(1+r^{2q}).
- **Lemma 3:** lengthening the time from t to tq gives r → r^q.

## 2. Theorem A (scale-free criterion)

**Theorem A.** Let s ≥ 10 and e(s) ≤ 1/25. Then for every integer n ≥ s, on the slice (2n)³,

 Σ_{i≥1}(λᵢ/λ₀)ⁿ ≤ e^{−n/(5s)}, and so λ₁ ≤ e^{−1/(5s)}λ₀.

The same holds on slices (2n+1)³ for n ≥ 5s/2.

The point is the form 1/s. With a fixed number of rounds the older statements lose track of the size of the box; here the loss is summed over all rounds.

**Lemma 4.** Let τ = 29/25, 0 < r ≤ 3/100, q ≥ 1 and ϱ = r·e^{τ(q−1)} ≤ 3/10. Then (1+r)^{2q}/(1+r^{2q}) ≤ G(ϱ).

*Proof.* At q = 1 both sides are equal. Compare the derivatives in q of the logarithms.

- Left: 2 log(1+r) + 2r^{2q}log(1/r)/(1+r^{2q}) ≤ 2 log(1+r) + 2r²log(1/r)/(1+r²).
- Right: 2τf(ϱ) with f(x) = x(1−x)/((1+x)(1+x²)). The sign of f′ is that of 1−2x−2x²−2x³+x⁴, positive on [0,3/10]. So the right side is at least 2τf(r).
- It remains to show h(r) ≤ τ, where h(r) = [log(1+r) + r²log(1/r)/(1+r²)]/f(r). From log(1+r) ≤ r − r²/2 + r³/3,

 h(r) ≤ H(r) = [(1 + r/2 − r²/6 + r³/3)(1+r²) + r(1+r)log(1/r)]/(1−r).

 Every factor increases on (0,1/e), so H(r) ≤ H(3/100) ≤ 29/25 (program). ∎

*Proof of Theorem A.* Let r_n be the radius after the round that reaches n, and y_n = log(1/r_n).

- **Start.** G(2042/100000) ≥ e^{1/25}, so r_s = 2042/100000 and y_s ≥ 3.8912.
- **One round** n → n+1 has q − 1 = 1/n. The three transverse steps multiply the radius by at most e^{3τ/n}, and the time step raises it to the power (n+1)/n. So y_{n+1}/(n+1) ≥ y_n/n − 3τ/n².
- **Radii stay small.** y_{n+1} ≥ y_n as long as y_n ≥ 3τ(1+1/n), and y_s ≥ 3τ·11/10. Inside a round the radius is at most r_s·e^{3τ/10} ≤ 3/100. So Lemma 4 applies in every step.
- **Sum.** Σ_{k≥s}1/k² ≤ 1/(s−1/2). So y_n/n ≥ [y_s − 3τ·s/(s−1/2)]/s ≥ [y_s − 3τ·20/19]/s ≥ 0.228/s.
- **Odd sides.** Three further transverse steps from 2n to 2n+1 cost 3τ/(2n) in y_n. For n ≥ 5s/2 and s ≥ 10 the rate stays at least 1/(5s). ∎

The constants are not optimised. In the exact rounds y_n/n stays above 1.14/s for s = 10 up to n = 60, and above 1.69/s for s = 25 up to n = 75.

## 3. Theorem B (the bridge)

**Hypothesis H(ℓ).** Couplings β_k and spacings a_k → 0 are given. There are integers s_k with s_k·a_k → ℓ and e(s_k) ≤ 1/25 at coupling β_k, for all large k.

**Theorem B.** Assume H(ℓ), and put m = 1/(5ℓ).

1. **Lattice.** For all large k and all n ≥ s_k the gap on the slice (2n)³, in physical units, is at least 1/(5s_k·a_k) → m. It does not depend on the volume.
2. **Continuum.** Let lattice observables converge to a field theory in the sense below. Then for every A in the span of time-ordered products of smeared fields at positive times, and every t ≥ 0,

 ⟨θA·τ_tA⟩ − |⟨A⟩|² ≤ e^{−mt}(⟨θA·A⟩ − |⟨A⟩|²).

 Hence the reconstructed theory has a unique vacuum, and its Hamiltonian has no spectrum in (0,m).

*Sense of the limit.* Correlations of gauge-invariant lattice observables at separated points converge, first a_k → 0 on symmetric tori of side L, then L → ∞, possibly along a subsequence. The observables may be renormalised and mixed in any way. The argument also covers the other order, with infinite volume first; it is then shorter, because no torus corrections occur.

*Proof of 2.* Fix k so large that s_k ≥ 10. Let N be the number of sites along a side of the torus. Write T̂ = T/λ₀ ≥ 0, with eigenvalues 1 = μ₀ > μ₁ ≥ …, μ₁ ≤ ρ = e^{−1/(5s_k)}. Let A live in a time slab of w steps, away from its two ends, with operator Â, and put M = N − 2w. Then, with Z = Tr T̂ᴺ = 1 + R_N,

 Z⟨θA·τ_jA⟩ = Tr(Â\*T̂ʲÂT̂^{M−j}) = |A₀₀|² + II + III + IV.

- **II** = Σ_{a≥1}μ_aʲ|A_{a0}|² ≤ ρʲ(Z⟨θA·A⟩ − |A₀₀|²), because at j = 0 all terms are nonnegative.
- **III** = Σ_{b≥1}μ_b^{M−j}|A_{0b}|² ≤ ρ^{M−j}·Z⟨A·θ_wA⟩, where θ_wA is the mirror image of A in the end of its slab.
- **IV** is the part with a, b ≥ 1. Put C = Â\*T̂ʲÂ, p = N/2 − 2w − j and Q = 1 − |0⟩⟨0|. Cauchy–Schwarz for traces gives

 IV ≤ Tr(QT̂^{N/2}·T̂^{p/2}CT̂^{p/2}) ≤ (R_N)^{1/2}·(Tr C T̂ᵖ C T̂ᵖ)^{1/2}.

 The function g ↦ Tr(C T̂ᵍ C T̂^{2p−g}) is convex and symmetric about p. So its value at p is at most its value at any fixed whole separation g ≤ p, which is Z times an ordinary correlation of four insertions. (For odd N the number p is a half-integer; T̂ ≥ 0 makes the powers meaningful.)
- **Mean.** In the same way |A₀₀ − Z⟨A⟩| ≤ (R_N·Z⟨θA·A⟩)^{1/2}.

By Theorem A, R_N ≤ e^{−(N−1)/(5s_k)}, which tends to e^{−L/(5ℓ)} as k → ∞. The correlations on the right converge at fixed L and stay bounded as L → ∞. So III, IV and the error in the mean vanish as L → ∞, Z → 1, and II gives the claim.

*From the inequality to the spectrum.* For v = [A] − ⟨A⟩Ω it says ∫e^{−tE}dν_v(E) ≤ e^{−mt}ν_v(total) for all t. If ν_v gave weight c > 0 to [0, m−ε], the left side would be at least c·e^{−(m−ε)t}, a contradiction for large t. These v are dense in the orthogonal complement of Ω. So H ≥ m there, and Ω is the only vacuum. ∎

## 4. The hypothesis is also necessary, up to the size of the box

Always e(n) ≤ 2 log(1+R_n) ≤ 2R_n. Two consequences.

- If H(ℓ) holds, then at every larger size ℓ′ the box number is at most 2e^{−ℓ′/(5ℓ)}, up to rounding ℓ′/a to an integer. Small once means exponentially small from there on.
- Conversely, suppose R ≤ 1/50 on a box with time extent ℓ and sides 2ℓ, for all small spacings. Then e ≤ 1/25 there, which is H(ℓ).

So H(ℓ) asks for nothing beyond what a confining theory should do. It is the same statement as "the vacuum dominates one box", in a form that finitely many integrals can decide at each fixed spacing.

## 5. Checks

- `bridge89.py`, integers only: the constants of Lemma 4 and Theorem A, and the exact rounds from s = 10, 16 and 25. Two controls that must fail do fail (τ = 23/20 and a smaller starting radius).
- The trace estimates for II, IV and the mean hold in 2000 integer examples (exact, in the test).
- Exploration in the two-dimensional Ising model above its critical temperature, from Kaufman's exact formula. There the spacing can really be sent to zero at fixed physical size:

| size × mass | e(s), s = 8 | s = 32 | s = 128 |
|---|---|---|---|
| 3 | 0.1544 | 0.1500 | 0.1498 |
| 4 | 0.0659 | 0.0632 | 0.0630 |
| 5 | 0.0273 | 0.0258 | 0.0257 |

 e(s) settles at a nonzero limit. For size × mass = 5 the criterion (with one transverse direction) gives gap·s ≥ 3.17 at s = 64; the exact value is 5.00. So the mechanism works in a model with a true continuum limit. It says nothing about whether H holds in Yang–Mills.

## 6. Relation to outside work (read in part, not checked)

- **Existence.** The Yang–Mills group's assessment of OpenAI's Lean construction (10 November 2026) accepts a Wightman theory as scaling limit of Wilson theory for every simple compact group, and says that uniqueness and the mass gap are not proved. A public outline gives the order of limits: spacing to zero at fixed volume along the whole sequence, then volume to infinity along a subsequence. This is the order in Theorem B. The source was read on 24 December 2026; section 8 gives the match.
- **The same kind of reduction** is claimed in preprint 202611.1282 (one inequality between two finite tori at one physical scale; version 2 has a Theorem F with a bound on many tori), in arXiv 2612.30552 (persistence of a gap at fixed physical scale; abstract read only) and in Zenodo 23963469 (one-cube condition). The first two say that the uniform estimate at small spacing is open. These must be cited; we claim no priority.

## 7. What remains for the mass gap

1. **H(ℓ) for one ℓ and all small spacings.** Open. Rough estimate from known SU(2) glueball and string data: ℓ ≈ 1.8/√σ ≈ 0.8 fm, so a box of about 0.8 × (1.6 fm)³. At β = 2.5 this is s ≈ 10, and s grows without bound as the spacing shrinks.
2. The range of the proof candidates, β ≤ 33/50 from s = 2 (Review 90), is at fixed coarse spacing. Pushing β up step by step, however far, never reaches H(ℓ) by itself. The missing step is control of e(s) through a renormalisation-group map: from small spacing down to an effective theory on a box with few sites, with error bounds good enough for 1/25.
3. An independent check of the match with the existence proof (section 8).

## 8. The match with the existence proof (Review 92, added 24 December 2026)

Source read: `yang-mills-group/OpenAI-YM-20261028` at `3456e5e` (`PublicWilson.lean`, `ChallengeSpec.lean`, `Construction.lean`, `YM/Source/Construction.lean`, `YM/Extraction/Pairs.lean`, `YM/Extraction/Banks.lean`, `YM/Lattice/Scale.lean`). **Read, not compiled and not reviewed here.** That the construction is correct is the assessment of the Yang–Mills group, not ours.

| Theorem B needs | In the construction | Where |
|---|---|---|
| Wilson weight, SU(2) | exp(−βΣ(1 − Re tr U_p/n)); for the defining representation n = 2, so β is the β used here | `wilsonEnergy`, `wilsonLaw`, `ConcreteSU2` |
| Symmetric periodic tori | sites (ℤ/l)⁴ with l = period·denominator | `Site`, `finiteMoment` |
| Even sides | the period is divisible by 4 | `Schedule.period_four` |
| Spacing first, then volume | full mesh limit at each fixed period, then the periods along a refined sequence | `Converges` |
| Boxes of one physical size at all spacings | the spacing is 1/d_N, and d_N divides d_{N+1} | `Schedule.denominator` |
| Gauge-invariant local observables, separated points | continuous invariant insertions with a fixed finite stencil; test functions supported away from coincident points | `WilsonRegularity`, `SeparatedTest` |
| The mirror image θA is again an observable | exact on the lattice: the reflected token at the reflected site is the complex conjugate of the token on the reflected field | `reflectedK` |

The last line is part of the detailed construction. The short public theorem does not state it.

**Two features need care.**

- *The coupling β(N,p) depends on the volume p as well as on the spacing.* So the hypothesis has to be asked along the whole family.
- *The limit is an average over phases.* The unselected limit S is ∫S^χdν(χ), where ν has full support and S^χ depends continuously on χ. The Wightman theory is built for one selected phase.

**Hypothesis H′(ℓ).** ℓ > 0 is a multiple of some 1/d_M. For all large p, and then for all large N, the box number at coupling β(N,p) with s = ℓ·d_N is at most 1/25.

**Theorem C (conditional).** Take the family of the detailed construction theorem for SU(2) in the defining representation, and assume H′(ℓ). Then for every volume sequence and refinement in that theorem

1. all phases coincide: S^χ = S for every χ;
2. the Hamiltonian of the constructed Wightman theory has no spectrum in (0, 1/(5ℓ)).

*Proof.*

- *The inequality for S.* Let A be a finite sum of smeared products of insertions with ordered times inside a slab, away from its ends. For fixed p and N the proof of Theorem B applies on the torus with side p-period·d_N. Theorem A covers its slice as soon as the period is at least 2ℓ. Every correlation used there, ⟨θA·τ_tA⟩, ⟨A⟩, ⟨A·θ_wA⟩ and the one with four insertions, is a smeared moment with a separated test function, because θA is again an observable. Take t to be a multiple of some 1/d_M; then it is a whole number of lattice steps for all large N. So all these numbers converge as N → ∞, and then along the volumes. This gives, for such t and by continuity for all t ≥ 0,

 S(θA·τ_tA) − |S(A)|² ≤ e^{−t/(5ℓ)}(S(θA·A) − |S(A)|²).

- *One phase.* Each S^χ comes from a Wightman theory. So S^χ(θA·τ_tA) ≥ |S^χ(A)|² for every t, because e^{−tH} ≥ 0 applied to A − S^χ(A). Integrate over χ: ∫|S^χ(A)|²dν ≤ S(θA·τ_tA). For t → ∞ the right side tends to |S(A)|² = |∫S^χ(A)dν|². So S^χ(A) does not depend on χ, first almost everywhere, then everywhere by continuity and full support. Translations and permutations carry this to all separated points.
- *The gap.* The selected theory therefore has the correlations S. Its vectors at ordered imaginary times are dense, and the inequality is the one of Theorem B. ∎

**What this means.** If the existence proof and the proofs in this note are correct, one inequality between partition functions, H′(ℓ) for one ℓ, is what is missing for the SU(2) mass gap in that theory. **It is OPEN, and it is the hard part.** The logic is not new: preprint 202611.1282 (version 2, Theorem F) treats the average over phases in the same way, with a bound on many tori instead of one box.

## Appendix. Lemmas 1 to 3 with proofs

Text of Review 82, section 2. Z(t;Σ) = Σᵢλᵢ(Σ)ᵗ is symmetric in the four sides of the lattice, D(t;Σ) = 2 log Z(t;Σ) − log Z(2t;Σ), and G increases on [0,1]. For given t and Σ let xᵢ = (λᵢ/λ₀)ᵗ for i ≥ 1, R = Σxᵢ and S = Σxᵢ², so that exp D = (1+R)²/(1+S).

**Lemma 1.** If exp D ≤ G(r) with r ≤ 1/4, then R ≤ r.
*Proof.* The numbers pᵢ = λᵢᵗ/Z satisfy Σpᵢ² = exp(−D) ≥ 1/G(1/4) = 17/25 > 1/2. So p₀ > 1/2 and R < 1. Since S ≤ R², G(R) ≤ exp D ≤ G(r). ∎

**Lemma 2 (longer transverse side).** Let exp D(t; 2t, v) ≤ G(r), r ≤ 1/4, 1 ≤ q ≤ 2, with v the other two sides. Then exp D(t; 2tq, v) ≤ (1+r)^{2q}/(1+r^{2q}).
*Proof.*
- Read the changing side as time. Z(t;2tq,v) = Σμᵢ^{2tq} over the slice (t,v), so it is at most Z(t;2t,v)^q. Also Z(2t;2tq,v) = Σλᵢ^{2tq} with the λᵢ of the slice (2t,v), the slice of the hypothesis. So the left side is at most (1+R)^{2q}/(1+P), P = Σxᵢ^{2q}. By Hölder P ≥ S^{2q−1}/R^{2q−2}.
- The right side of the claim increases in r. So r may be lowered until (1+R)² = G(r)(1+S). By Lemma 1, still R ≤ r and S ≤ R² ≤ r² ≤ 1/16.
- For s between S and r² define R(s) by (1+R(s))² = G(r)(1+s). Then R(s)² ≥ s, because G(r) ≥ G(√s). Put h(s) = (1+s)^q/(1+s^{2q−1}R(s)^{2−2q}). At s = S this is the bound divided by G(r)^q. At s = r² one has R(s) = r, and h gives the claim.
- h increases: the term w = s^{2q−1}R(s)^{2−2q} is at most s^q and its derivative at most (2q−1)w/s. So it suffices that q(1+s^q) ≥ (2q−1)s^{q−1}(1+s), that is q ≥ s^{q−1}[(2q−1)+(q−1)s]. For s ≤ 1/16 this follows from q·16^{q−1} ≥ 1 + 3.77(q−1) ≥ 1 + (2+1/16)(q−1). ∎

**Lemma 3 (longer time).** If exp D(t;Σ) ≤ G(r), r ≤ 1/4 and 1 ≤ q ≤ 2, then exp D(tq;Σ) ≤ G(r^q).
*Proof.*
- Put m = R²/S ≥ 1 and y = S/R. By Hölder Σxᵢ^q ≤ m·y^q and Σxᵢ^{2q} ≥ m·y^{2q}. So it is enough to treat m equal values y, with real m ≥ 1.
- Let ϱ(y) solve G(ϱ) = (1+my)²/(1+my²). It exists for all smaller y too, and ϱ ≥ my because (1+my)²/(1+my²) ≥ G(my).
- The logarithmic derivative of ϱ/y has the sign of [(m−1)y/2]/[1+(m−1)y/2] + 2ϱ²/(1+ϱ²) − 2my²/(1+my²), which is ≥ 0 since ϱ² ≥ m²y² ≥ my². So ϱ(y^q)/y^q ≤ ϱ(y)/y, and with y ≤ ϱ(y) ≤ r this gives ϱ(y^q) ≤ ϱ(y)^q ≤ r^q. ∎

**One round** takes D(n;(2n)³) to D(n+1;(2n+2)³): Lemma 2 three times, once for each transverse side, then Lemma 3, all with q = (n+1)/n.
