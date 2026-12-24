# Review 102 — The error is proportional to the box number, not added to it

Review 101 bounded the box-number error of a fitted model by `8d/(1−d)`, with `d` the relative operator
distance. That bound is **additive**: it does not care how small the box number itself is. Wherever the
landing could possibly work the box number is already far below the threshold, and an additive bound throws
that away. This note replaces it with a multiplicative one, and the practical difference is a factor of
about a hundred in what the fit has to achieve.

**Status of each claim.** Lemma J0, Theorem J and Corollary J1 are **proved**, and certified per instance
by exact integer arithmetic. The arithmetic in section 4 is **computed** from them. No node changes status,
the checked homogeneous endpoint stays at β ≤ 17/50, and the continuum mass gap stays OPEN.

## 1. The two bounds side by side

Write `a_i = λ_i/λ_0` for the eigenvalue ratios of a positive operator and `S_n = Σ_{i≥1} a_iⁿ`, so that

    exp(e) = (1 + S₂)² / (1 + S₄) .                                                  (1)

> **Lemma J0.** `S₄ ≤ S₂`, because every `a_i` lies in `[0,1]`. Hence by (1), `S₂ ≤ exp(e) − 1`.

> **Theorem J.** Let `A`, `B` be positive semidefinite with `(1−d)B ⪯ A ⪯ (1+d)B` and `r = (1+d)/(1−d)`.
> Then
>
>     exp(e_A)  ≤  ( 1 + r² (exp(e_B) − 1) )² .                                       (2)

*Proof.* The form order gives `a_i(A) ≤ r·a_i(B)` for every `i`, so `S₂(A) ≤ r²S₂(B)`; and `S₄(A) ≥ 0`.
Put both into (1) and apply Lemma J0 to `B`. ∎

No eigenvalue is computed anywhere: (2) is a statement about four traces, and the program checks it in that
form.

> **Corollary J1.** For a target `e_A ≤ g`, (2) is satisfied as soon as
>
>     r² ( exp(e_B) − 1 )  ≤  exp(g/2) − 1 .                                          (3)
>
> **The admissible relative distance grows as the model's box number falls.** Theorem H does the opposite:
> its condition `8d/(1−d) ≤ g` does not mention `e_B` at all.

## 2. What that is worth

Take the threshold `g = 1/25` of Review 89 and a model whose own box number is `e_B = 0.002`, which is the
order of magnitude the blocking measurements produce where the coarse coupling is small.

| | condition on the relative distance `d` | admissible `d` |
|---|---|---|
| Theorem H (Review 101) | `8d/(1−d) ≤ 1/25` | `d ≤ 0.0050` |
| Theorem J (3) | `r²·0.002 ≤ exp(1/50) − 1 = 0.0202` | `d ≤ 0.52` |

A factor of **about a hundred**. Carrying that through the crude triangle inequality over a slice of 192
plaquettes — `d = e^v − 1`, `v ≤ 192 ε` — the per-plaquette requirement on the unexplained part of the
blocked action moves from

    2.6 × 10⁻⁵   (Review 101)      to      2.2 × 10⁻³   (here) ,

and the second number is inside the range the blocking measurement actually shows for the fitted extra
couplings at weak smearing. That is the first time in this chain that a requirement and a measurement have
been within reach of each other, and it is a requirement on a **local** quantity.

It is still a requirement, not a result: nobody has bounded the unexplained part.

## 3. The program

`tight102.py` certifies Theorem J and Theorem H on the same exact integer instances, over two families —
generic positive matrices, and *gapped* ones built as a dominant rank-one direction plus a small matrix,
which is the regime where a box number is small and therefore the regime the landing lives in.

    R102_J ... |cases=851|violations=0|eigenvalues=NONE
    R102_J0 ... |instances=851
    R102_COMPARE both_hold=851|generic_J_tighter=108_of_402|gapped_J_tighter=246_of_449
                 |small_box_number_J_tighter=313_of_377
    R102_CONTROLS rejected=6/6

Read honestly: **J is not always the better bound.** On generic matrices, where the box number is of order
`log 2`, H wins three times in four. Restricted to instances whose box number is genuinely small —
`exp(e_B) − 1 ≤ 1/4`, checked exactly — J wins in **313 of 377**. The remainder are cases where the
distance is itself tiny, so that H's factor `r⁴` is close to one and beats J's factor of two. Both bounds
are proved, both are checked on every instance, and the right one to use depends on where you are.

Lemma J0 is checked in the only form that needs no eigenvalues: the trace sequence `Tr Bⁿ` is log-convex,
`Tr B² · Tr B⁶ ≥ (Tr B⁴)²` and `Tr B⁴ · Tr B⁸ ≥ (Tr B⁶)²`.

## 4. Where the open problem now stands

Unchanged in kind, smaller in size. What is needed is a bound on `v`, the operator norm on one time slice
of the part of the blocked action the fit does not explain. Two hypotheses still stand behind everything
here: the time-local transfer representation, and positivity of the transfer operator — both asked for by
Review 94 and neither established.

Two things would improve the number further, and neither is done:

1. **Replace the triangle inequality.** Bounding `v` by 192 times a per-plaquette size assumes the local
   terms add coherently. A cluster expansion pays far less; the coarse theory sits at a coupling near 0.04,
   deep in the region where such expansions converge.
2. **Keep `S₄`.** Theorem J discards `S₄(A) ≥ 0`, which costs a factor of two. Retaining it needs a lower
   bound on `S₄`, which needs the dimension or a second spectral input.

## 5. Scope

* Theorem J is about any two positive operators. It assumes nothing about Yang–Mills, about the blocking
  being good, or about the perturbation being small — only the form order.
* Theorem B of Review 89 as a whole, Theorem D of Review 94 for the real blocking, the estimates of
  Reviews 85 to 93, the laws of Review 98 and the corrections of Reviews 99 and 100 are untouched.
* **Review:** written by an AI and checked by the same AI. No second reviewer, no human review, no external
  review.
* **The continuum mass gap is OPEN.**
