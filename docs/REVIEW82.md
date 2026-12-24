# Review 82: a transfer gap for 0 < β ≤ 1/2 from one 2×2×2×2 torus (proof candidate)

Date: 2026-12-23. Programs in [`review82/`](../review82/). Expected outputs were frozen at `bf76c6b` before the import ([targets](REVIEW82-REPLAY-TARGETS.md)). **Post-exploration replication, not a prospective prediction.**

| Part | Evidence | Status |
|---|---|---|
| Box number e(2) ≤ 359/10000 on (0, 1/2], and the rounds up to all even sides | `half82.py`, integers only | MEASURED_PASS |
| The same number from separate code; census of the lowest states | `recon82.py`, integers only | MEASURED_PASS |
| Doubling step in an exactly solvable model | `tests/test_review82.py` | MEASURED_PASS |
| The inequalities behind the numbers (sections 2 to 8) | written proof below | WRITTEN PROOF, by one AI, re-derived by a second AI reviewer; no human review |

**Class: PROOF CANDIDATE. The checked homogeneous endpoint of this repository stays at β ≤ 17/50 (Review 72).** That result is of another kind: it holds for frozen surroundings of any type and has a larger gap bound at smaller coupling, above 2/3 at β = 13/40.

## 1. Statement

SU(2) lattice gauge theory in four dimensions, Wilson weight exp(β·½Tr U) per plaquette, periodic lattices. Let λ₀ > λ₁ ≥ … ≥ 0 be the eigenvalues of the one-step transfer matrix on all gauge-invariant functions of the slice L³, winding sectors included.

> **For every 0 < β ≤ 1/2 and every even L ≥ 4: λ₁ ≤ (835/1000)·λ₀.** So the gap −log(λ₁/λ₀) is at least 0.18 per lattice step, uniformly in L.

The proof has two parts.

1. **One number for one box.** With e(2) = 2 log Z(2;4,4,4) − log Z(4;4,4,4), sections 3 to 7 show e(2) ≤ 359/10000 for all these β, using estimates on the 2×2×2×2 torus only.
2. **From the box to all volumes.** Section 2 turns that number into the gap (section 8).

`half82.py` evaluates every bound with integers. `recon82.py` recomputes part 1 with separate code.

**Not claimed:** other boundary conditions, odd sides, non-cubic slices, uniqueness of the infinite-volume state, β > 1/2, or the continuum.

## 2. The criterion

Z(t;Σ) = Σᵢλᵢ(Σ)ᵗ is the partition function of the periodic lattice with time extent t and slice Σ. It is symmetric in its four sides. Put D(t;Σ) = 2 log Z(t;Σ) − log Z(2t;Σ) and G(r) = (1+r)²/(1+r²), which increases on [0,1]. For a given t and Σ let xᵢ = (λᵢ/λ₀)ᵗ for i ≥ 1, R = Σxᵢ and S = Σxᵢ², so that exp D = (1+R)²/(1+S).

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

**One round** takes D(n;(2n)³) to D(n+1;(2n+2)³): Lemma 2 three times, once for each transverse side, then Lemma 3, all with q = (n+1)/n. A round with any q ≤ 2 multiplies a radius r ≤ 1/200 by at most (11/5)³ < 11 in the transverse steps, because (1+r)⁴(1+s²) ≤ (1+s)² for s = 11r/5, r ≤ 1/24.

## 3. Flux weights and the doubling step

Normalise every plaquette weight to f(U) = exp(β·½Tr U)/z = Σ_{n≥0}(n+1)aₙχₙ(U), with z = z(β) = 2I₁(β)/β, a₀ = 1, aₙ = I_{n+1}(β)/I₁(β). Write u = a₁. Then 0 < aₙ ≤ uⁿ, because I_{n+1}/I_n decreases in n; `half82.py` also checks it from the series on every cell.

A **centre twist** in a coordinate plane replaces U by −U on one stack of plaquettes in that plane. There are 64 twists m on a four-dimensional torus. The **flux weights** N[f], f a set of planes, are defined by Z[m] = Σ_f(−1)^{f·m}N[f].

Fix a direction d as time.
- T_{m′} = F^{1/2}KF^{1/2}, where F > 0 is the product of f over the slice plaquettes with the twist m′ of the three planes without d, and K is convolution with f on each slice link followed by averaging over gauge transformations. K ≥ 0 since all aₙ ≥ 0.
- A twist in a plane containing d inserts a centre symmetry, which commutes with T_{m′}. Its joint eigenvalues are the charges e, sets of planes containing d.
- So for f = e ∪ b, with b the planes without d: Σ_b(−1)^{b·m′}N[e∪b] = Tr_e(T_{m′}ⁿ) ≥ 0 for each m′, where n is the length of side d.

Three consequences.

1. |N[e∪b]| ≤ N[e], for every choice of d.
2. If all planes of f share a direction, then N[f] ≥ 0.
3. **Doubling.** Let U bound |N| on the torus with side n, and let N′ be the weights with side 2n. For every subgroup B of the sets b:

 Σ_{b∈B}N′[e∪b] ≤ Σ over the cosets C of B of (Σ_{c∈C}U[e∪c])².

*Proof of 3.* Tr_e(T²ⁿ) ≤ (Tr_e Tⁿ)² for each m′. Average over the m′ orthogonal to B. The left side becomes the sum over B, and Parseval turns the right side into the sum over cosets. ∎

**The flux-free weight is at least 1 on every torus,** N[∅] ≥ 1.
*Proof.* N[∅] is the average over m′ of Tr₀(T_{m′}ⁿ) ≥ ⟨1,K^{1/2}FK^{1/2}1⟩ⁿ = (∫F_{m′})ⁿ, since the constant function has charge 0 and K1 = 1. By Jensen this is at least the n-th power of the average of ∫F_{m′}, which is the flux-free weight one dimension lower. In two dimensions with A plaquettes it is Σ_{n even}aₙᴬ ≥ 1. ∎ Without twists the same argument gives **Z(4;4,4,4) ≥ 1**. The factors z cancel in e(2): both terms contain 1536 plaquettes.

## 4. States and two estimates

K is diagonal in the spin-network basis s with labels n on the links, with eigenvalue κₛ = Πaₙ ≤ u^{E(s)}, E(s) = Σn.

**Lowest states when all sides are 2.** Neighbours are joined by two different links. The links with odd n have even degree at every site of a bipartite graph, so their number is even and E is even. If e contains direction j, both layers of j-links contain an odd link, so E ≥ 2|e|. If e = ∅ and s is not constant, then E ≥ 4: a single label 2 is not gauge invariant, and labels 1,1 form a charged winding line. On the 2³ slice (`recon82.py` enumerates them):

| E | Charge | States | Sum of sup\|s\|² |
|---|---|---|---|
| 2 | one direction | 4 winding lines χ₁(P) | 4·4 = 16 |
| 4 | none | 24 plaquettes χ₁(p), 18 pairs of parallel lines, 12 lines χ₂(P) | 24·4 + 18·16 + 12·9 = 492 |

**Trace.** For time extent 2, Tr_e(T²) = Σ_{s,s′}κₛκₛ′|⟨s|F|s′⟩|² over states of charge e.

**Kernel bound.** For every field U: K(U,U) = Σₛκₛ|s(U)|² ≤ B, with

- B₃ = (E z(2β|g₁+g₂+g₃|)³)^{4/3}/z(β)²⁴ on the 2³ slice,
- B₂ = E z(2β|g₁+g₂|)²/z(β)⁸ on the 2² slice,

where the gᵢ are independent uniform unit quaternions and z(r) = 2I₁(r)/r.
*Proof.* K(U,U) = ∫Πf(g_xU_lg_y⁻¹U_l⁻¹)dg over the links l = (x,y) of a slice of dimension k. Colour the sites black and white. Integrating a black g_x gives z(β|S_x|)/z^{2k}, where S_x = Σ_y 2A_{xy}g_y runs over its k white neighbours and A_{xy} is the average of two rotations. Every white site has k black neighbours, so the generalised Hölder inequality with exponents k bounds the integral over the white sites by Π_x(E z(β|S_x|)ᵏ)^{1/k}. The function v ↦ z(β|v|)ᵏ is convex and rotation invariant and each g_y is uniform. So replacing one A_{xy} after the other by the identity cannot decrease the expectation. ∎

The constant function contributes exactly 1. So in every charge sector the other states satisfy Σκₛ|s(U)|² ≤ B − 1.

**Use.** If a sum runs over s with κₛ ≤ κ and over all s′ of a set, then Σκₛκₛ′|⟨s|F|s′⟩|² ≤ κ·Σκₛ′‖Fs′‖² ≤ κ·E F²·sup Σκₛ′|s′|².

## 5. The 2³ torus

F₂ denotes the slice weight on the 2² torus, with four plaquettes. Two-dimensional sums are exact: E F₂ = Σ(±1)ⁿaₙ⁴. With f(U)² = (z(2β)/z(β)²)·f_{2β}(U), E F₂² ≤ ef₂ := (z(2β)/z(β)²)⁴Σaₙ(2β)⁴. The weights W of the 2³ torus satisfy

- W[∅] ≤ W₀ := (Σ_{n even}aₙ⁴)² + (Σ_{n odd}aₙ⁴)² + 2u⁴(ef₂ − 1) + u⁴ef₂(B₂ − 1);
- one plane: |W| ≤ w₁ := u²ef₂(B₂ − 1);
- two or three planes: |W| ≤ w₂ := u⁴ef₂(B₂ − 1), because two planes in three dimensions share a direction.

The three parts of W₀ are: both states constant, exactly one constant, none constant. So on the 2³ slice of the 2⁴ torus, for every twist, E F ≤ W₀ + 3w₁ + 4w₂; the average of (E F)² over the twists is ΣW² ≤ W₀² + 3w₁² + 4w₂²; and E F² ≤ M := (z(2β)/z(β)²)²⁴·(W₀ + 3w₁ + 4w₂ at coupling 2β).

**Insertions.** For g = χ₁(p), χ₂(P) or χ₁(P)χ₁(P′) with P, P′ neighbouring parallel lines, choose a time direction for which g lives on one 2² slice, and expand E[Fg] as a trace.

| g | Both states constant: at most Σaₙ⁴ times | sup\|g\| |
|---|---|---|
| χ₁(p) | Σaₙ³bₙ, bₙ = (n·aₙ₋₁ + (n+2)aₙ₊₁)/(n+1) | 2 |
| χ₂(P) | Σ_{n≥1}aₙ⁴ | 3 |
| χ₁(P)χ₁(P′) | 2Σaₙ²aₙ₊₁² | 4 |

If exactly one state is constant the other is neutral, so κ ≤ u⁴. If none is, κ ≤ u², with Cauchy–Schwarz for the product of the two matrix elements. Together these terms add at most sup|g|·ef₂·(2u⁴ + u²(B₂ − 1)). If P and P′ differ in both transverse coordinates, put them on different slices. Then the constant state meets only charged states, and |E[Fχ₁(P)χ₁(P′)]| ≤ 4u²ef₂(1 + B₂). Call the four bounds p₁, q₂, q_a (neighbours) and q_d (diagonal). Twists only change signs.

## 6. The 2⁴ torus

**Flux-free weight,** averaged over the slice twists. U[∅] ≤ 1 + x with

x = W₀² + 3w₁² + 4w₂² − 1 + 2u⁴Q₄ + 2u⁶M + M(492u⁸ + 2u⁶(B₃ − 1)), Q₄ = 24p₁² + 12q_a² + 6q_d² + 12q₂².

The terms are: both states constant; one constant and the other with E = 4, or E ≥ 6; none constant with both E = 4, or at least one E ≥ 6. Among the 18 pairs of parallel lines, 12 are neighbours and 6 diagonal.

**One charge.** U ≤ y₁ := u⁴M₂ + 32u⁶M + u⁴M(B₃ − 1), M₂ = 4(W₀+3w₁+4w₂+q₂)² + 8q_a² + 4q_d². The terms are: both states winding lines (χ₁² = 1 + χ₂); one of them; none.
**Two and three charges.** U ≤ y₂ := u⁴M(B₃ − 1) and U ≤ y₃ := u⁶M(B₃ − 1).

By consequence 1 of section 3 every flux f ≠ ∅ satisfies |U[f]| ≤ y_k, where k is the largest number of its planes through one direction.

## 7. From 2⁴ to the box

Double directions 1 and 2 with the doubling step. For a flux without charge, B = {∅, b} and N[∅] ≥ 1 give an upper bound for N′[b]. It is used only if all planes of b share a direction (then N′[b] ≥ 0). All other fluxes use consequence 1. Finally, with direction 3 as time,

Z(2;4,4,4) = Σ_eTr_e(T⁴) ≤ Σ_e(Tr_eT²)².

For e = ∅ the inner trace is regrouped by direction 2 and bounded with B = {∅, plane 01}. With Z(4;4,4,4) ≥ 1 this gives exp e(2) ≤ (bound of Z(2;4,4,4))² ≤ exp(359/10000). `half82.py` covers (0, 1/2] by 23 cells, with numerators at the right end and denominators at the left end; the largest value is exp e(2) − 1 ≤ 0.036500761.

## 8. The gap

The smallest r with G(r) ≥ exp(359/10000) is below 0.018283. The rounds n → n+1 run from n = 2 to n = 63, and every radius satisfies rₙ ≤ 0.835ⁿ, so (λ₁/λ₀)ⁿ ≤ R ≤ rₙ gives the claim for L = 2n. At n = 63 moreover 121·rₙ ≤ 0.835ⁿ. A round of ratio q ≤ 2 gives r_{qn} ≤ (11rₙ)^q ≤ 0.835^{qn}, and 121·r₂ₙ ≤ (121·rₙ)² carries the condition to 2n. By induction every n ≥ 2 is covered. ∎

## 9. Earlier work

- **The one-box criterion is not new, in four dimensions either.** It goes back to the Haldane-gap proof attributed to OpenAI. Grover (arXiv 2611.07400, Eq. 14) states a finite test in any number of space dimensions. Sussman–Alpöge and Francescato (repository `su2-3d-gap-area-law`) use it for three-dimensional SU(2), with a split into electric sectors on small tori; that repository also states a four-dimensional doubling lemma. Rémondière's preprint and the preprint 202611.1282 give finite-torus criteria in four dimensions. Lemmas 1 to 3 are our own derivation of a version for this purpose.
- **Not found elsewhere so far:** bounding the four-dimensional box number from the 2⁴ torus alone, the kernel bound of section 4, and a gap of 0.18 for 0.46 < β ≤ 1/2. "Not found" is weaker than "new": several texts could not be read in full.
- **Outside claims, not replayed here:** Rajabu, gap above 0.23 for β ≤ 0.46; Kang, gap above 5.27·10⁻⁵ for β ≤ 0.56. A fuller list is in [Review 90, section 6](REVIEW90.md).

## 10. Replay

```
python3 -B -m unittest tests.test_review82 -v
```

About two minutes: normal and `-O` outputs, the frozen values, the doubling step in three-dimensional Z₂ gauge theory with exact integers, and five negative controls.

## 11. Review status

- Written by an AI (Claude). A second AI reviewer, started without knowledge of the work, re-derived every step, reproduced all cells with its own interval arithmetic and tested the inequalities on Z₂ and Q₈ gauge theory and on SU(2) samples. It found no error that affects the result. The arguments it had to supply are included above. It is an AI of the same family as the author, so shared blind spots are possible.
- **No owner read of Review 82 is recorded. No external review.**
- **The continuum mass gap is OPEN, and this result does not bear on it.**
