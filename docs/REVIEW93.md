# Review 93: the transfer gap for 17/25 ≤ β ≤ 59/80 (proof candidate, continues Reviews 82, 85, 88, 90 and 91)

Date: 2026-12-24. Programs in [`review93/`](../review93/). Expected outputs were frozen at `d963a07` before the import ([targets](REVIEW93-REPLAY-TARGETS.md)). **Post-exploration replication, not a prospective prediction.** Read [Review 82](REVIEW82.md), [Review 85](REVIEW85.md), [Review 88](REVIEW88.md), [Review 90](REVIEW90.md) and [Review 91](REVIEW91.md) first.

| Part | Evidence | Status |
|---|---|---|
| Box number on [17/25, 59/80] and the rounds up to all even sides | `reach93.py`, integers only | MEASURED_PASS |
| The same numbers from separate code; states of energy 6 from the cycle space | `recon93.py`, integers only | MEASURED_PASS |
| The remainder lemma in an exactly solvable model | `tests/test_review93.py` | MEASURED_PASS |
| The inequalities behind the numbers (sections 3 and 4) | written proof below | WRITTEN PROOF by one AI, checked by the same AI; reviewed by the repository owner, as he reports; no second reviewer |

**Class: PROOF CANDIDATE. The checked homogeneous endpoint of this repository stays at β ≤ 17/50 (Review 72).**

## 1. Statement

SU(2), four dimensions, weight exp(β·½Tr U) per plaquette, periodic cubic slices of even side ≥ 4.

| Range | Box number | Result | Gap per step |
|---|---|---|---|
| 17/25 ≤ β ≤ 73/100 | e(2) ≤ 359/10000 | **λ₁ ≤ 0.835·λ₀** (Review 91 has it up to 27/40) | ≥ 0.18 |
| 73/100 ≤ β ≤ 59/80 | e(2) ≤ 408/10000 | **λ₁ ≤ 0.91·λ₀** (new range) | ≥ 0.094 |

With Reviews 82, 85, 88, 90 and 91 this covers 0 < β ≤ 59/80 = 0.7375. It uses all of them. The interval 27/40 ≤ β ≤ 17/25 keeps the weaker rate of Review 91.

## 2. The waste

Notation of Review 91. The slice has j open directions, F = F_j is its weight, and s are the gauge-invariant states with kernel eigenvalue κₛ ≤ u^{E(s)}. The remainder is R_j = Σκₛκₜ|⟨s|F|t⟩|² over neutral s, t that are both different from the constant. Review 91 bounds the part with E ≥ 6 by

- u⁶·E F²·sup Σκₜ|t|², and
- 2u¹⁰·E F²·Σ sup|s|² for pairs with one state of energy 4 (sup|s|² is 4, 9 or 16, although E|s|² = 1).

At β = 0.72 this is 90 % of R₀.

## 3. Two changes

**Lemma E (remainder).** Let L be the neutral states with E = 4 and H those with E ≥ 6. Then

 R_j ≤ Σ_{L×L} κₛκₜ|⟨s|F|t⟩|² + 2u⁶ Σ_{s∈L} κₛ E F²|s|² + E F²·sup_x Σ_{s∈H} κₛ²|s(x)|².

*Proof.* Bessel's inequality gives Σₜ|⟨s|F|t⟩|² ≤ E F²|s|². For s ∈ L, t ∈ H use κₜ ≤ u⁶. For s, t ∈ H use κₛκₜ ≤ ½(κₛ² + κₜ²) and the symmetry of the matrix elements. ∎

The gain in the last term is the square: κₛ² instead of u⁶κₛ. For E ≥ 8 it is at most u⁸κₛ, and Lemma B of Review 91 bounds the sum. For E = 6 the states are listed (section 4), and the 96 products of a line l and a disjoint loop use |s|² ≤ 4χ₁(l)² with the mean of Lemma F.

**Lemma F (means).** Write F² = φⁿ·G. Here φ = z(2β)/z(β)², n is the number of plaquettes and G is the slice weight at coupling 2β. Split the slice into two 2×2 layers, and let |s|² = g₀g₁ with g_i ≥ 0 on layer i. Then, for any centre twist,

 E F²|s|² ≤ φⁿ·√(T(g₀)T(g₁)), T(g) ≥ Tr(AK̂AK̂), A = G₂g,

where G₂ is the layer weight and K̂ the kernel at coupling 2β with v = a₁(2β). One may take

 T(g) = (E A)² + 2v⁴·E A² + E A²·h₀₀ + Σ_{d=1,2}[v⁴ Σ_{l,l′}⟨l|A|l′⟩² + 2v⁶ Σ_l E A²χ₁(l)² + E A²·h₁₀] + E A²·h₁₁.

The sums run over the two winding lines l, l′ of direction d. The h are suprema of Σκₛ²|s|² over the states with E ≥ 4 of each charge: 48v⁸ + 36a₂⁴ + v⁶(B − 1), 16v⁸ + v⁶B and 80v⁸ + v⁶B, where B bounds the neutral kernel of the 2×2 slice (Review 88).

*Proof.*

1. If the direction between the layers is periodic, E G g₀g₁ = Tr(A₀K̂A₁K̂), up to a sign on charged states. This is at most √(Tr(A₀K̂)²·Tr(A₁K̂)²).
2. Expand Tr(AK̂AK̂) = Σκ̂ₛκ̂ₜ|⟨s|A|t⟩|² charge by charge; A preserves charge. Neutral: constant with constant, constant with E ≥ 4, and E ≥ 4 with E ≥ 4 as in Lemma E. One charge: the two lines have κ̂ = v². Two charges: E ≥ 4 only.
3. If the direction is open, there is one kernel only: E G g₀g₁ = ⟨A₀|K̂|A₁⟩ ≤ E A₀·E A₁ + v⁴‖A₀‖‖A₁‖, which is below the same bound.
4. Opening a direction inside a layer replaces coefficients by those of the constant 1, and all terms are ≥ 0. So the numbers of the fully periodic layer serve for all j. ∎

**The numbers in T(g).**

- g a class function of one straight line or of one plaquette: E A, E A² and the parallel elements ⟨l|A|l′⟩ are exact two-dimensional sums, as in Review 88.
- Any g ≥ 0 on curves whose complement in the layer is one annulus or one disk: E G₂g ≤ E g·Σ(m+1)²a_m⁴, because |χ_m| ≤ m+1. This covers a line with a crossing line, kinked loops and loops of charge (1,1).
- A line l₀ with ψ = 1 + ψ′, crossed by l and l′ (l ≠ l′): |E G₂ψ(l₀)χ₁(l)χ₁(l′)| ≤ E G₂χ₁(l)χ₁(l′) + (Σ_{m≥1}(m+1)²a_m²)²·‖ψ′‖. If one of the two strips carries the label 0, the integral over its piece of l₀ vanishes.
- Otherwise Cauchy–Schwarz.

With g = 1 this also improves the bound of E F₀² itself: φ²⁴·1.53 instead of φ²⁴·2.21 at β = 0.73.

**Charged weights.** The same two lemmas apply to y₁, y₂, y₃:

- y₁ ≤ u⁴·(lines with lines) + 2u⁶·(lines with the 16 kinked loops), both as in Review 88, + 2u⁸ΣE F²|l|² over 4 lines + u⁸ΣE F²|s|² over the 16 kinked loops + E F²·h.
- y₂ ≤ u⁸ΣE F²|s|² over the 32 states with E = 4 + E F²·h. These are 8 disjoint pairs of lines, 8 loops, and 8 crossing pairs with two states each.
- y₃ ≤ E F²·h.

Here h = u¹²C₆ + u⁸·sup K₀, and C₆ is in section 4.

**Smaller point.** A line in the label 2 has κ = a₂², not u⁴. This is now used in the block L×L.

## 4. States of energy 6

Found by enumeration. For labels all equal to 1, the sum of |s|² over the states of one label set is at most 4^c, where c is the number of independent cycles. Reason: Σ|s|² is an integral of products of 2χ₁ over the group variables at the sites; every closed loop that touches the rest at one site gives a factor at most 4.

| Charge | Label sets | C₆ (ϱ = a₂²/u⁴, ϱ₃ = a₃⁴/u¹²) |
|---|---|---|
| neutral | 128 loops, 96 line + loop, 96 theta graphs (sup 12), 48 pairs of lines joined by a link of label 2 (sup 16/3) | 512 + (96 line + loop by means) + ϱ(1152 + 256) |
| one | 388 | 5376 + 768ϱ + 1584ϱ² + 64ϱ₃ |
| two | 272 | 2048 + ϱ·1408/3 |
| three | 288 | 6144 |

## 5. Result

`reach93.py`, integers only, 59 cells, 100 s. Largest exp e(2) − 1: 0.035997 for β ≤ 73/100 (allowed 0.036552) and 0.041324 for β ≤ 59/80 (allowed 0.041643).

| At β = 0.73 | Before | Now |
|---|---|---|
| R₀ | 0.00289 | 0.00039 |
| x | 0.0126 | 0.0094 |
| y₁, y₂, y₃ | 0.0118, 0.0164, 0.0027 | 0.0058, 0.0016, 0.0003 |

## 6. Checks

| Check | Result |
|---|---|
| Second program `recon93.py` on the separate chain, 46 other cells | same range; at β = 59/80 x, y₂, y₃ and all R_j agree within 2·10⁻⁹; y₁ is slightly smaller (0.006255 against 0.006282) |
| States of energy 6, found in two different ways (enumeration; cycle space of the link graph) | same lists; 3364 states, equal to the count of the older state counter |
| Lemma E in Z₂ gauge theory, exact, every centre twist: 1 to 3 open directions at activities 1/20, 4/25, 1/4; none open at 4/25 | bound holds; ratio to the exact value below 1.09 for activity ≤ 4/25 |
| Means of Lemma F by sampling at β = 0.73 (support only) | all below the bounds: e.g. E G·\|χ₁(p)\|² = 1.45 against 2.37, neighbouring lines 1.25 against 2.25, E G = 1.15 against 1.53 |
| x at β = 59/80 by sampling (support only) | 0.00938 ± 0.00018 against the bound 0.01007 |
| Changes that must be refused: wrong rate, a cell beyond the range, larger kernel, larger means, one state missing | all 5 refused; CI has its own list |
| Normal and `-O` mode, both programs | same output |

Both programs use the same formulas. The programs check the arithmetic. The owner reports that he reviewed this note himself (24 December 2026: "Human jesse. Good"). Another AI, whose report the owner forwarded, checked the cover of both programs and found a wrong number in a description, now corrected; it did not review the lemmas.

## 7. What is not claimed

- No record and no priority. Known claims by others: 0.56 (Kang), 0.67 to 0.79 (Stapleton; unsupported as it stands, Review 90), and 0.711 with free boundary (mentioned by Kang, source not found).
- No second reviewer of the lemmas and no external review.
- The checked homogeneous endpoint of the repository stays 17/50.

## 8. What limits the range now

The route used here goes through lattices of side 2 and ends near β = 0.9 even with perfect weights (measured). The box number e(2) itself stays below its threshold up to about β = 1.3 (measured), but this route cannot follow it there. The continuum at β = 5/2 needs a box of side about 10, and a proof of that kind is out of reach of these estimates. *Corrected on 24 December 2026: the first version said that the box of side 2 itself ends near 0.9.* **More work on this number does not bring the continuum closer.** The missing piece is the box inequality at small spacing (hypothesis of Review 89).
