# Review 103 — The factor of two, and one hypothesis discharged

Review 102 left two items on its list and stood on two hypotheses. This note settles one of each.

**Status of each claim.** Lemma K and Theorem L are **proved**, and certified per instance by exact integer
arithmetic. The arithmetic in section 3 is **computed** from them. No node changes status, the checked
homogeneous endpoint stays at β ≤ 17/50, and the continuum mass gap stays OPEN.

## 1. Lemma K — the factor of two

Review 102 bounded `S₂ ≤ exp(e) − 1`. That is loose by a factor of two whenever `S₄ ≪ S₂`, which is exactly
where the landing lives: for a small box number, `e ≈ 2S₂`, so the true bound is `S₂ ≈ (exp(e) − 1)/2`.

> **Lemma K.** With `u = exp(e) − 1 ≤ 1`,
>
>     u S₂² − 2 S₂ + u  ≥  0 ,                                                      (K1)
>
> and `S₂` is on the lower branch, so `S₂ ≤ s` for every rational `s ≤ 1` with `u s² − 2 s + u ≤ 0`.

*Proof.* `Σ a_i⁴ ≤ (Σ a_i²)²` gives `S₄ ≤ S₂²`, so
`exp(e) = (1+S₂)²/(1+S₄) ≥ (1+S₂)²/(1+S₂²)`, which rearranges to (K1). The quadratic is non-negative
outside its two roots `r₋ ≤ 1 ≤ r₊`; Lemma J0 of Review 102 gives `S₂ ≤ u ≤ 1 ≤ r₊`, so `S₂ ≤ r₋`. Any `s`
with `s ≤ 1` and the quadratic non-positive lies between the roots, hence `s ≥ r₋ ≥ S₂`. ∎

For small `u` the lower root is `u/2`, half of what Review 102 used. Putting it into Theorem J:

    exp(e_A)  ≤  ( 1 + r² s )² .                                                    (K2)

No square root is ever taken: the program picks `s` on an exact rational grid and verifies the quadratic as
an integer inequality.

## 2. Theorem L — the positivity hypothesis

Reviews 101 and 102 both assumed the coarse transfer operator is positive. That hypothesis can be removed.

> **Theorem L.** If the fine weight is reflection positive about a plane, and the blocking kernel is a
> product over sites of one and the same factor, then **the blocked weight is reflection positive about the
> image of that plane.**

*Proof.* Let `θ` be the reflection and `F` a function of the coarse variables on one side. Then

    Σ_V W(V) · θ(F)(V) · F(V)  =  Σ_u ρ(u) · Σ_V ∏_j k(V_j, u_{jb}) · θ(F)(V) · F(V) .

The kernel is a product over sites, so the inner sum factorises into a function of the fine variables on one
side and its reflection on the other: it equals `g(u_left) · θ(g)(u_right)` with
`g(u) = Σ_{V right} ∏_{j right} k(V_j, u_{jb}) F(V)`. Reflection positivity of `ρ` finishes it. ∎

Nothing in the argument is special to this kernel beyond its being a product over sites, and nothing is
special to the group. The blocking used in Review 97 is a projected smearing followed by decimation, which
is a product over sites by construction.

**So of the two hypotheses carried since Review 94, one is discharged.** What stands is the first: that the
blocking kernel's stencil is smaller than the block, so that the blocked weight is a product over time
slices and has a transfer operator at all. That is a property of the blocking one chooses, and it holds for
one smearing step per blocking step.

## 3. What the two together are worth

For the threshold `1/25` and a model box number of `2/1000`:

| | admissible relative distance `d` | per-plaquette requirement |
|---|---|---|
| Review 101 (Theorem H) | 0.0050 | 2.6 × 10⁻⁵ |
| Review 102 (Theorem J) | 0.52 | 2.2 × 10⁻³ |
| here (Lemma K) | **0.64** | **2.6 × 10⁻³** |

Lemma K is a seventeen per cent gain, not a hundredfold one — the factor of two in `S₂` becomes a factor
`√2` in `r` and less than that in `d`. It is worth having and it is not the thing that is still missing.

## 4. The program

`sharp103.py`. The blocked weight is computed by its exact transfer-matrix form,
`W_T(V) = Tr(∏_j D(V_j) Mᵇ)`, which was checked against brute-force enumeration before being used.
Reflection positivity is certified as positive semidefiniteness of the half-space Gram matrix, by the
decomposition of Review 98.

    R103_K ... |cases=224|sharper_than_review_102=217
    R103_L ... |cases=96|broken=0|discharges=THE_POSITIVITY_HYPOTHESIS_OF_REVIEWS_101_AND_102
    R103_CONTROLS rejected=6/6

Lemma K is sharper than Review 102's bound in 217 of 224 instances; in the remaining seven the grid's
resolution does not separate them. The six controls include a weight that is genuinely **not** reflection
positive, so that the Gram check is shown to be able to fail.

## 5. What is still missing

One thing, unchanged since Review 101, and it is the large factor: **the triangle inequality over the
slice.** Bounding the operator norm of the unexplained action by 192 times a per-plaquette size assumes the
local terms add coherently, which they do not. A cluster expansion pays far less. Everything else in this
chain is now either proved or reduced to that one estimate:

* the bulk cancels — proved, Review 101 §1;
* the error is controlled by the relative operator distance — proved, Theorem H;
* the control is multiplicative in the box number — proved, Theorem J;
* the constant in that is sharp — proved, Lemma K;
* the transfer operator is positive — proved, Theorem L;
* the blocked weight has a transfer operator at all — a property of the chosen blocking;
* **the unexplained part of the blocked action is small in operator norm — open.**

## 6. Scope

* Theorem L assumes the fine weight is reflection positive. For the Wilson action about a plane of sites
  that is classical; it is not reproved here.
* Theorem B of Review 89 as a whole, Theorem D of Review 94 for the real blocking, the estimates of
  Reviews 85 to 93, and the corrections of Reviews 99 and 100 are untouched.
* **Review:** written by an AI and checked by the same AI. No second reviewer, no human review, no external
  review.
* **The continuum mass gap is OPEN.**
