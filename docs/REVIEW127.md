# Review 127 — the whole blocked weight at strong coupling, a limit on Review 112, and corrections to Review 126

**Class: written proof with certified arithmetic, one obstruction, and errata.** The mathematics of
sections 1 to 6 was supplied by the operator on 27 December 2026 as a research note written by an AI. It
was read here line by line by a second AI, which found no error, and is written out again below. **The
repository owner reports that he reviewed it himself, 27 December 2026.** No external review is recorded. The
frozen receipts say `human_review=NONE`, which was true when they were fixed. [Replay targets](REVIEW127-REPLAY-TARGETS.md), frozen before the programs.

**What it does not do.** It moves no endpoint: `β ≤ 1/15` lies inside the checked range `β ≤ 17/50`. It
does not prove the two decade constants of Review 110. The continuum mass gap remains OPEN.

## 1. Setting

Normalised Haar measure on SU(2), `b = β/2`, `χ₁ = Tr`, `d = n+1`. One fine face carries
`k_b(U) = exp(b χ₁(U))/c₀(b) = 1 + Σ_{n≥1} d a_n(b) χ_n(U)`. Write `ρ_n = d a_n` and `A = B²`.

The fine lattice has sides `(TB, 4B, 4B, 4B)`, `T = 2` or `4`, periodic. The coarse variable on each
coarse edge is the ordered product of its `B` fine links (straight decimation, no smearing). Three
objects must be kept apart:

* `W_T(V)`, the blocked weight, which keeps the partition factor `Z_T = ∫W_T dV`;
* `D_T(V) = Π_P D_B(V_P)`, the product over coarse plaquettes of the disk density
  `D_B = 1 + Σ d a_n^A χ_n`, whose coefficient `ρ_n^A/d^(A−1)` is the one Review 126 corrected;
* the box number `e(2B) = 2 log Z₂ − log Z₄`, in which the factors `c₀(b)` cancel because the longer box
  has twice as many fine faces.

**Theorem S.**

| Wilson coupling | B | `sup_V` of the relative error of `W_T` against `D_T` | `e(2B)` in absolute value |
|---|---:|---:|---:|
| `β ≤ 1/27` | 2 | `5436015/10¹²` | `115910431/10¹²` |
| `β ≤ 1/27` | 3 | `27228004/10¹²` | `54457491/10¹²` |
| `β ≤ 1/15` | 2 | `2713535260/10¹²` | `6691317028/10¹²` |
| `β ≤ 1/15` | 3 | `13299710751/10¹²` | `26957954502/10¹²` |

All four box numbers are below the registered `359/10000`. Every representation, surface and interaction
is kept. All 17 couplings probed by Reviews 109 to 111 have `b ≤ 1/55`, so the first two rows cover them.

## 2. Proof: dividing out the disks

Fix `V`. By a gauge transformation at the interior vertices of each coarse path, put `V_e` on one link of
the path and the identity on the others. The links on coarse paths are now fixed and all other links are
free. Every fine face has at least two free links.

Write `k_b = 1 + f`, expand the product over faces, and join two chosen faces when they share a free link.
Different connected components have disjoint free links, so the integral factorises, with activity
`z_C(V) = ∫ Π_{P∈C} f(U_P)` for a component `C`. Since `∫f = 0`, the activity vanishes if some free link is
used once. Call `C` **closed** when every free link it uses is used at least twice.

Inside one coarse plaquette only the full disk of `B²` faces is closed, so its activity is exactly
`D_B(V_P) − 1`. Distinct disks share no free link. Fix a compatible family of closed non-disk components
and sum over all disks compatible with it: the result is the product of `D_B` over the disks not excluded.
Dividing by `D_T` leaves one inverse factor for each excluded disk. A component of `m` faces uses at most
`4m` free links and each lies in at most one disk, so it excludes at most `4m`. If `|D_B − 1| ≤ δ < 1` and

    w_C = |z_C| / (1−δ)^(4|C|),        U = Σ_{C closed, not a disk} sup_V w_C ,

then `|W_T/D_T − 1| ≤ Π(1 + sup w_C) − 1 ≤ e^U − 1 ≤ U/(1−U)`, and `|log(W_T/D_T)| ≤ U/(1−2U)` when
`2U < 1`.

## 3. Proof: bounding one activity

**Norms.** With `Q₂ = b/(1−2b)`, `Q₄ = (1.19 + b/2)Q₂` and `Q₆ = (1.31 + b/2)Q₂`, the Haar norms of `f` in
`L²`, `L⁴`, `L⁶` are at most `Q₂`, `Q₄`, `Q₆`. The moments of `χ₁` of order 2, 4, 6 are 1, 2, 5, and
`1.19⁴ > 2`, `1.31⁶ > 5`. Use `|e^{bχ₁} − 1| ≤ b|χ₁|e^{2b}`, `c₀ − 1 ≤ b²e^{2b}/2`, `e^{2b} ≤ 1/(1−2b)`, and
for `L²` that the variance is at most the mean square about 1. By Parseval `Σρ_n² ≤ Q₂²`, so
`δ = 2^(2−A) Q₂^A` is allowed.

**Charging.** Let `j_e ≥ 2` be the number of faces of `C` on the free link `e`. Integrate the free links in
increasing order of `j_e`, applying Hölder with exponent `j_e`. By invariance of Haar measure each incident
factor becomes a constant, the `L^{j_e}` norm of `f`. So each face pays once, at `j(P)`, the least `j_e`
among its free links.

**Boundary.** A free link lies on six faces, so the faces next to `C` across free links number at most
`Σ_e (6−j_e) ≤ Σ_{P∈C} 4(6−j(P))/j(P) ≤ Σ_{P∈C} h(j(P))` with `h = 8, 4, 4, 1, 1` for `j = 2, …, 6`.

**Domination.** Suppose `Q₂/(1−δ)⁴ ≤ p(1−p)⁸`, `Q₄/(1−δ)⁴ ≤ p(1−p)⁴` and `Q₆/(1−δ)⁴ ≤ p(1−p)`. Then

    sup w_C ≤ p^|C| (1−p)^|∂C| ,

which is exactly the probability that `C` is the occupied cluster of a given face of `C` when faces are
occupied independently with probability `p`. For one root these events are disjoint, so large components
are controlled by a probability, with no count of surfaces.

## 4. Proof: adding up

**Up to nine faces** the closed sets are counted completely (`enum127.py`). Through any one face there are
at most 1, 4, 20, 24 of sizes 4, 6, 8, 9 at `B = 2`, and 4, 1 of sizes 6, 9 at `B = 3`, and no others. Every
one of size `B²` is a disk. Every face of a fundamental cell is used as a root, 96 and 486 of them, so no
symmetry is assumed. The supplied note used two other enumerations on 43 symmetry classes; the counts
agree.

**Ten faces and more.** Grow a set from its root: if some free link is used once, add one of the at most
five other faces on the least such link; if the set is closed, add any neighbour, at most `8m` choices at
size `m`. Any larger closed set is reached this way through ten-face sets inside it. So the number of
ten-face prefixes per root is at most `H₁₀`, where `H₁ = 1` and `H_{m+1} = 5H_m + (8m−5)C_m`:
2,066,508 and 1,974,692. The occupied cluster has ten faces or more and is closed with probability at most
`H₁₀p¹⁰`.

Put `x = Q₆/(1−δ)⁴`. There are `384T·B⁴` fine faces, and a component of `m` faces is seen from `m` roots, so

    U ≤ 384T·B⁴ ( Σ_{m≤9, m≠B²} C_m x^m/m + H₁₀p¹⁰/10 ).

Take `(b, p) = (1/54, 1/37)` and `(1/30, 1/17)`. The three inequalities of section 3 hold there, and for every
smaller `b`, since the left sides increase with `b`. The bound at `T = 2` is half of that at `T = 4`, and the
disks add at most `δ/(1−δ)` each, so with `u` the bound at `T = 4`

    |e(2B)| ≤ 2 ( u/(1−2u) + 1536 δ/(1−δ) ).   ∎

## 5. Theorem N — the relative remainder cannot hold for every representation

Reviews 109 to 111 widen the disk coefficient of **each** representation by one relative error. Review 112
records that as underived. It cannot be derived in that form for all representations.

Take the `4 × 8³` lattice, `B = 2`, and a `2 × 2` space-time rectangle. Let `r_n` be the expectation of `χ_n` of
its boundary, so the disk value is `d a_n⁴`. Let `m = 3·8³ = 1536`, the number of links, and also of
plaquettes, in a spatial slice. Then for every `n ≥ 1`

    r_n / (d a_n(b)⁴)  ≥  (n+1)² b⁶/256 · exp(−(28m+3)b²) ,

which grows without bound in `n`. At `b = 1/55` and `n = 2³⁴` it exceeds `2902/1000`, while Review 110 allows
at most `1151796/10⁶`.

*Proof.* Let `F(W) = exp(b M(W))`, with `M` the sum of `χ₁` over the spatial plaquettes of a slice, and
normalise the temporal weights by `c₀(b)`. Fix the slices `U`, `V` at times 1 and 3. The slices at times 0
and 2 are then independent and enter in the same way, so with `A(U,V)` the matrix that carries `R_n` of the
two-link side at time 0 back to time 1,

    Z r_n = ∫ F(U)F(V) ‖A(U,V)‖²_HS dU dV .

Let the side be `hk`. Replace `h` by a three-link detour `Q` round a neighbouring square, for **one**
fundamental factor only: with `J : V_n → V_{n−1} ⊗ V₁` the isometric embedding, put
`X(U) = J†(R_{n−1}(h) ⊗ R₁(Q))J R_n(k)`. Then `‖X‖²_HS ≤ d`. The five links of `X` are distinct, so averaging
against the temporal weights multiplies `X` by `λ = a_{n−1}a₁³a_n`. The end transformations cancel, and since
`J R_n(h) = (R_{n−1}(h) ⊗ R₁(h))J` and the partial trace of `JJ†` over `V_{n−1}` is `(d/2)·1`,

    ∫ Tr(X†A) dU dV = λ (d/2) j ,        j = ∫ F(W) χ₁(Q⁻¹h) dW .

Cauchy–Schwarz gives `Z r_n ≥ d λ² j² / (4(∫F⁻¹)²)`. Four bounds finish it.

* `Q⁻¹h` bounds one plaquette, so `j = m⁻¹∫M e^{bM}`. Flipping the sign of the link in direction `i` at `x` by
  `(−1)^(x₁+…+x_{i−1})` flips every plaquette, so `M` is symmetric, and `j = m⁻¹∫M sinh(bM) ≥ b m⁻¹∫M² = b`.
* `∫F⁻¹ ≤ c₀(4b)^(m/4) ≤ exp(2mb²)` and `Z ≤ c₀(6b)^(8m/6) ≤ exp(24mb²)`, by Hölder as in section 3.
* `a_{n−1}/a_n ≥ (n+1)/b`, term by term.
* `a₁(b) ≥ (b/2)exp(−b²/2)`. ∎

**Scope.** This is about very large `n`. For the 16 representations the reviews use, the bound is far below
one and decides nothing. It does not touch the disk identity of Review 126.

## 6. What this leaves of Review 112's open item

* **The whole weight, one step, `β ≤ 1/15`:** Theorem S supplies an error bound, in a different form from
  the one Reviews 109 to 111 assume.
* **One relative error for every representation:** impossible, by Theorem N.
* **One relative error for the 16 in use:** undecided.
* **Review 110's decades, `10⁻⁷` and `10⁻³²`:** still conditional. The bound of Theorem S is at least 345
  times larger than the one-step value it would have to resolve, and the second step starts from a weight
  that is no longer a product of plaquette weights.

## 7. In the supplied note and not registered here

* A bound on the normalised joint law of the coarse links up to `β ≤ 5/2` at `B = 64` and `81`. It was read
  without finding an error and its four numbers were recomputed in integers. It says the coarse links become
  nearly independent and nearly uniform, so the box number sits in the partition functions.
* A sufficient target for the box number, a mutual information `I ≤ 0.01705`. **It is not an easier
  problem.** When the slab kernel is close to rank one, `I` and `e` agree to leading order, so the target asks
  for `e` near `0.017` where the criterion needs `0.04`. In exploratory tests on small kernels, done in
  floating point and outside every certificate, `2I/e` was close to 2. The trial-vector test in the note's
  section 10 does not have this loss.

## 8. Corrections to Review 126

The mathematics and every number of Review 126 stand. These statements about it were wrong.

1. **`sharp111c.py` prints the superseded formula.** Its receipt says `rho^9_over_(n+1)^12` and
   `rho^4_over_(n+1)^4`. It computes with the right exponents, 8 and 3. `sharp111d.py` prints them.
2. **"The single-line fix and nothing else changed" is false.** The pinned self-tests of all three programs
   were changed too, and the two decades in `close110c.py`.
3. **The reason given for the error's survival is false.** Review 126 said every strip check in the three
   programs agreed with the wrong formula, and that no test used a patch with an interior vertex. The three
   programs contain no strip check. Their self-tests used the 2 × 2 and 3 × 3 patches, and pinned the values
   the wrong formula gives. The formula was only ever tested against itself.
4. **Review 117's smallest headroom does not move.** It is 22 and comes from Review 108. The smallest among
   the corrected Review 109 values is 3111354482.
5. **Not every headroom column matched the audit.** The departures match digit for digit. Review 109's
   headroom at `1/100` is 3295351785 against its own older cap, and the audit's is 3111354482 against the cap
   of Review 110.

The frozen receipts and programs of Review 126 are not rewritten. Its note is corrected and says so.

## 9. Provenance

SHA-256 of the four files supplied by the operator: note `dc034a254b8b9089fa8dff9c00e2d9d95d470172e5a749516f1334a6d557e1d3`,
its PDF `9edf1cf1b0eb183eeb332eb79f11e616c358294866017f80183a4b7032862b21`, checker `792df2df6de5907ea15646516f0ea028aa2c32c5f111ce190b8b2752cc54bb13`,
receipt `3062d06f176068b1fb130efede476b5dc08b29b89f46b679058ad44db6acbca0`.

The supplied checker was run and reproduces its receipt in both Python modes. **It is not imported**: it uses
rational-number and mathematics libraries, which this repository excludes. The programs here were written
independently and use integers only. All eight of the note's bounds were recomputed and agree.

One of thirteen source mutations tried is not counted: changing the marker that forbids a face, in
`enum127.py`, from one nonzero value to another has no effect the program can see.
