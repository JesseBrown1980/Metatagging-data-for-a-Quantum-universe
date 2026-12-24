# Review 101 — The box-number error of a model, bounded

> **CORRECTED BY [REVIEW 104](REVIEW104.md), 24 December 2026.** Corollary H2 below claims that a bound on
> the operator norm of `log A − log B` delivers the order of quadratic forms. **That implication is false**:
> the exponential is not operator monotone. **H2 as stated is withdrawn.** What it delivers, by Weyl's
> inequality applied to the logarithms, is the two-sided eigenvalue comparison
> `(1−d)λ_i(B) ≤ λ_i(A) ≤ (1+d)λ_i(B)` — which is the only thing Theorem H, and Theorems J and K of the
> later notes, ever use. The hypothesis is therefore strictly weaker than stated and every conclusion
> stands unchanged.

Review 100 ended with one question, sharply posed: **how far can the box number of a fitted local model be
from the box number of the weight it was fitted to?** Until that is answered no fitted action bounds
`e(2b)`. This note answers it, in the transfer-matrix language, and the answer carries no factor of the
volume.

**Status of each claim.** Theorem H and its two corollaries are **proved**, and certified per instance by
exact integer arithmetic. The reduction in section 5 is **claimed**. No node changes status, the checked
homogeneous endpoint stays at β ≤ 17/50, and the continuum mass gap stays OPEN.

## 1. The bulk cancels by itself

Suppose the coarse weight is time-local, so that its partition function on the torus with `T` slices is the
trace of the `T`-th power of a positive operator — the hypothesis Review 94 already needed, that the
blocking kernel's stencil is smaller than the block. Then

    exp(e_A) = (Tr A²)² / Tr A⁴ .                                                    (1)

Replacing `A` by `cA` leaves (1) alone. **That is the cancellation of the bulk, exactly, with no expansion
and no estimate.** Everything about the box number is in the ratios of the eigenvalues, and nothing is in
the overall scale — which is why a fit error proportional to the volume could never have mattered, and why
the part that does matter is a *relative* error.

## 2. Theorem H

> **Theorem H.** Let `A` and `B` be positive semidefinite with
>
>     (1 − d) B  ⪯  A  ⪯  (1 + d) B        in the order of quadratic forms, 0 ≤ d < 1.
>
> Then for every `n ≥ 1`,
>
>     (1 − d)ⁿ Tr Bⁿ  ≤  Tr Aⁿ  ≤  (1 + d)ⁿ Tr Bⁿ ,                                  (2)
>
> and, with `r = (1 + d)/(1 − d)`,
>
>     r⁻⁴ exp(e_B)  ≤  exp(e_A)  ≤  r⁴ exp(e_B) .                                    (3)

*Proof.* The form order gives `(1−d)λ_i(B) ≤ λ_i(A) ≤ (1+d)λ_i(B)` for every `i`, by the min–max
characterisation of the eigenvalues. Summing the `n`-th powers, which are increasing on the non-negative
reals, gives (2). Then (1) and (2) at `n = 2` and `n = 4` give (3). ∎

> **H1.** `|e_A − e_B| ≤ 4 log r ≤ 8d/(1 − d)`. **The bound does not grow with the size of the operator**,
> that is, with the volume of a time slice: a relative error of `d` costs about `8d` in the box number
> however large the lattice is.
>
> **H2.** If `log A − log B` has operator norm at most `v`, then `e^{−v} B ⪯ A ⪯ e^{v} B`, so Theorem H
> applies with `d = e^v − 1`.

## 3. The program

`bound101.py` certifies Theorem H on exact integer instances. The order of quadratic forms is certified by
the decomposition of Review 98 — an integer matrix is positive semidefinite exactly when the symmetric
elimination with the pivot kept as a factor runs to the end with no negative pivot — applied to the two
integer matrices `(q + p)B − qA` and `qA − (q − p)B`, with `d = p/q`. For each pair the program finds the
**smallest** `d` on an exact rational grid for which the order holds, and only then checks the bound.

    R101_H ... |cases=168|trace_bounds=672|largest_distance_needed=62/64|no_volume_factor=YES
    R101_H1 ... |cases_within_one_eighth=118_of_168
    R101_PURITY ... |checked_on=168_PAIRS
    R101_CONTROLS rejected=6/6

The purity line is the operator form of a statement already in this chain: `(Tr A²)² ≥ Tr A⁴` for every
symmetric `A`, by Cauchy–Schwarz on the squared eigenvalues, so **every box number is at least zero**. It is
the transfer-operator version of the step Review 82 proves by hand.

No eigenvalues are ever computed. No division, no solver, no floating point.

## 4. What this does and does not settle

**Settles.** The error of a fitted model is controlled by one number, the relative operator distance between
the true transfer operator and the model's, and the control is uniform in the volume. The question Review
100 left open — "how much can a local perturbation move a finite-volume free-energy difference?" — has the
answer `8d/(1−d)` for the box number, with `d` the relative distance, and that is sharp enough to use.

**Does not settle.** Three things, and the third is the live one.

1. The time-local transfer representation. The blocked weight must be a product over time slices for (1) to
   hold at all. Review 94 asked for this and it is still a hypothesis.
2. Positivity of the transfer operator. Also a hypothesis; it needs reflection positivity of the blocked
   weight, which Review 94 noted is not automatic.
3. **A bound on `v`**, the operator norm on one time slice of the part of the blocked action the fit does
   not explain. This is now the whole of the open problem.

## 5. What `v` would have to be

By H2 and H1, the budget `397/10⁴` of Review 93 is met when `8(e^v − 1)` is below it, that is when
`v ≲ 5 × 10⁻³`. The operator norm of a sum of local terms over a time slice is at most the sum of their
norms, so for a slice of 192 plaquettes a *uniform per-plaquette* bound of about `2.5 × 10⁻⁵` on the
unexplained action would do it. That is a demanding number and this note does not claim it is attainable.
It is, however, a **local** number: a statement about one plaquette's worth of the blocked action, not
about a finite-volume free energy. The reduction from the second kind of statement to the first is what
this note contributes.

The crude step is the triangle inequality on the slice, which pays the full 192. A cluster expansion would
pay far less, because the terms do not add coherently. That is the same tool Review 97 §7 and Review 100 §6
pointed at, and it is now needed for a plainly local estimate rather than for a free-energy difference.

## 6. Scope

* Theorem H is about any two positive operators. Nothing in it is special to Yang–Mills, and nothing in it
  needs the blocking to be good — only the relative distance to be known.
* Theorem B of Review 89 as a whole, Theorem D of Review 94 for the real blocking, the estimates of
  Reviews 85 to 93, the laws closed in Review 98 and the corrections of Reviews 99 and 100 are untouched.
* **Review:** written by an AI and checked by the same AI. No second reviewer, no human review, no external
  review.
* **The continuum mass gap is OPEN.**
