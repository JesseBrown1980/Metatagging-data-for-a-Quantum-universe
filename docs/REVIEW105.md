# Review 105 — The triangle inequality over the slice, replaced

**Date.** 24 December 2026. **Class.** Replacement of an estimate. **Status.** DRAFT_CHECKED.
**Review level.** Written by an AI and checked by the same AI. No second reviewer, no human review and no
external review are recorded.

## What this is about

Reviews 101 to 104 reduce the box-number error to a single two-sided comparison of spectra,

    (1 − d) λ_i(B)  ≤  λ_i(A)  ≤  (1 + d) λ_i(B)   for every i,                 (N)

with `r = (1+d)/(1−d)`. Review 104 showed that only the **spread** of `log A − log B` matters. Everything
after that is proved. The one large factor still in the way was not in any of those theorems — it was in
the single estimate used to *supply* `d`.

The unexplained part of the blocked action is a sum of one local term per plaquette of the time slice.
`d` was bounded by the triangle inequality:

    d  ≤  (plaquettes on the slice) × (size of one term)  =  N ε .               (OLD)

With `N = 192` and the budget `d ≤ 64/100`, this demands `ε ≤ 333/100000` per plaquette. Worse, the
requirement falls off as `1/N`, so it gets harder as the slice grows and can never survive a continuum
limit. This note replaces it.

## Lemma R0 — (OLD) cannot be improved as it stands

*The triangle inequality is tight for the spread.* Let the state be labelled by `s ∈ {0,…,N}` and let the
`j`-th term be the diagonal operator that is one unit on the states with `s > j` and zero on the rest.
Each term has spread exactly one unit. They commute, so nothing cancels, and their sum is the operator
with entry `s`, whose spread is exactly `N` units.

So the volume factor in (OLD) is a real feature of the spread and not slack in the bound. **Any gain has
to come from not asking for the spread over the whole slice at all.** Certified at
`N = 1, 2, 3, 8, 24, 192`.

## Theorem R — the comparison is only needed on the low-lying spectrum

Write `S_m(X) = Σ_{i≥2} (x_i/x_1)^m`, so that `exp(e_X) = (1 + S_T)² / (1 + S_{2T})`.

> **Theorem R.** Let `A, B` have positive eigenvalues in decreasing order. Suppose
> (i) `(1−d) b_i ≤ a_i ≤ (1+d) b_i` for `i ≤ k`, and
> (ii) `a_i ≤ Λ b_i` for `i > k`.
> Then, with `r = (1+d)/(1−d)` and `μ = Λ/(1−d)`,
>
>     S_T(A)  ≤  r^T S_T^{≤k}(B)  +  μ^T S_T^{>k}(B),      exp(e_A)  ≤  (1 + that)² .

*Proof.* Hypothesis (i) at `i = 1` gives `a_1 ≥ (1−d) b_1`. For `2 ≤ i ≤ k`,
`a_i/a_1 ≤ (1+d) b_i / ((1−d) b_1) = r (b_i/b_1)`; for `i > k`, `a_i/a_1 ≤ Λ b_i/((1−d) b_1) = μ (b_i/b_1)`.
Raise to the power `T` and sum. Then `exp(e_A) = (1+S_T(A))²/(1+S_{2T}(A)) ≤ (1+S_T(A))²` because
`S_{2T}(A) ≥ 0`. ∎

The point is where `Λ` now sits. The crude, volume-sized bound `Λ = e^{Nε}` is still all we have for the
high end of the spectrum — but it no longer multiplies the error. **It multiplies only the spectral tail
`S_T^{>k}(B)` of the model, which is exponentially small.** Certified on **462** integer instances with no
violation; in **270** of them the comparison (N) of Review 104 fails somewhere on the tail, so the theorem
applies where Review 104's hypothesis does not hold at all.

## Theorem S — a sum over excitation levels in place of a sum over plaquettes

Theorem R still treats the tail crudely. Theorem S treats it properly, and this is where the volume factor
leaves the requirement.

> **Theorem S.** Suppose the eigenvalues of `B` other than the first carry a level `m(i) ≥ 1` with
> (S1) `b_i ≤ b_1 β^{m(i)}`  (level suppression),
> (S2) `#{ i : m(i) = m } ≤ C N^m / m!`  (level counting), and
> (S3) `a_i/a_1 ≤ α^{m(i)} (b_i/b_1)`  (a bounded distortion **per excitation**).
> Then
>
>     S_T(A)  ≤  C Σ_{m≥1} (N^m / m!) (α β)^{T m} ,
>
> which is small as soon as `N (α β)^T` is small.

*Proof.* `S_T(A) = Σ_{i≥2} (a_i/a_1)^T ≤ Σ_{i≥2} α^{T m(i)} (b_i/b_1)^T ≤ Σ_{i≥2} (α β)^{T m(i)}`, then
group by level and apply (S2). ∎

Compare the two hypotheses. (OLD) caps the distortion of **every** eigenvalue by a single number, and the
worst eigenvalue is the one at the top of the spectrum, built from about `N` quanta — which is exactly why
it forces `ε ∼ 1/N`. (S3) caps the distortion **per excitation** and **places no cap at all on the total
across the slice.** That is the form a convergent cluster expansion delivers, and it is why the volume
factor disappears from the requirement.

Certified on **867** integer instances with no violation; in **243** of them some eigenvalue is distorted
by more than two excitations' worth, so a single uniform cap at `α²` would not have covered them.

## Corollary S1 — the budget

Frozen inputs: threshold `1/25`, model box number `1/500`, slice `N = 192`, separation `T = 2`,
`β = 1/439` (chosen so that the level-one term reproduces the model's own box number), `C = 1`, levels up
to four, head share of the budget `15/16`. Everything below is an exact rational found by bisection on a
grid of `10⁻⁶`.

| quantity | value |
|---|---|
| largest admissible `exp(e_A) − 1` | `19803/10⁶` |
| **old route** cap on every eigenvalue, `r` | `3146664/10⁶` |
| **old route** cap per plaquette, `f` with `f^192 ≤ r` | `1 + 5988/10⁶` |
| **Theorem R** head cap `r` | `3046745/10⁶` |
| **Theorem R** tail cap `Λ`, at tail `10⁻⁴ / 10⁻⁶ / 10⁻⁸ / 10⁻¹⁰` | `1.74 / 17.39 / 173.87 / 1738.72` |
| **Theorem S** cap per excitation, `α` | `4436565/10⁶` |
| **Theorem S** cap on the total across the slice | none |
| ratio of the per-excitation allowance to the old per-plaquette allowance | `3436565/5988 ≈ 574` |

The last line is a ratio of two allowances measured in different units — one per excitation, one per
plaquette — and is reported as such. The unit-free statement is the one in the row above it: **Theorem S
places no cap on the total distortion across the slice**, so the requirement no longer carries `N` at all.

A control makes the contrast falsifiable: taking the allowance Theorem S gives one excitation and applying
it instead to each of the 192 plaquettes under the old route is rejected, by an enormous margin.

## What is not claimed

The level-wise hypothesis (S3) — that a local perturbation moves an `m`-quantum state by a factor at most
`α^m` — **is the new open input. It is not proved here.** It is what a convergent cluster expansion for
the blocked weight would supply, and it is strictly weaker than (OLD), which is the point. Review 105
replaces one open problem by a weaker open problem; it does not close it.

Likewise (S1) and (S2) are properties of the *model's* spectrum, which is ours to compute, but they are
stated here as hypotheses and verified only on instances.

**Every conclusion of Reviews 101, 102, 103 and 104 is unchanged.** Nothing here is a status promotion:
`YM4-LANDING-R94` stays CONDITIONAL, the checked homogeneous endpoint stays at `β ≤ 17/50`, and the
continuum mass gap stays **OPEN**.

## The check

Integers only: no floating point, no division except exact floor division, no square roots, no eigenvalue
solver. Eigenvalues appear only as the entries of diagonal matrices, where the theorems are spectral and
nothing is lost. `python3 -I -X utf8 cluster105.py` and the same with `-O` produce byte-identical output,
frozen as `cluster105.hbp`. Eight negative controls, all rejected:

1. the head hypothesis (i) dropped;
2. the tail hypothesis (ii) dropped;
3. the level suppression (S1) dropped;
4. the level counting (S2) dropped;
5. the per-excitation hypothesis (S3) dropped;
6. Lemma R0 claimed with a strict inequality;
7. the budget taken one grid step past its boundary;
8. the per-excitation cap applied per plaquette under the old route.
