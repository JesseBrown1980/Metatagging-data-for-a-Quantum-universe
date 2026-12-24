# Review 100 — What the Review 97 procedure returns, and the correction of Review 99

**This note corrects Review 99**, which itself corrected Review 97. Review 99's Theorem F is a true
statement; its Corollary F2 drew a conclusion from it that does not apply to what was done, and that
corollary is **withdrawn**. The landing reading of Review 97 stays withdrawn, for a different and sharper
reason set out below. Corollary F1 of Review 99 stands, and so does Theorem E of Review 97.

**Status of each claim.** Theorem G and its four corollaries are **proved**, and checked by exact integer
arithmetic in the solvable model of Review 94. The measurement in section 4 is **computed** in that same
model, in integers. No node changes status, the checked homogeneous endpoint stays at β ≤ 17/50, and the
continuum mass gap stays OPEN.

## 1. Where Review 99 went wrong

Review 99 wrote the coarse model as `M_T = W_T / n_T` with a constant `n_T` free on each torus, observed
correctly that `e_M − e(2b) = log n₄ − 2 log n₂`, and concluded that the box number is not identified.

The step that fails is the last one. The fitted weight of Review 97 is

    M_T(V) = exp( γ S(V) + Σ_i c_i O_i(V) ) ,

an explicit local weight with **no constant term at all**. And a constant added to a local action is a
constant per site, so it is proportional to the volume, hence to `T`, and it cancels from
`2 log Z(2) − log Z(4)` exactly. There was never a free `n_T`. Review 99's Theorem F describes a rescaling
that nobody performed.

## 2. Theorem G

> **Theorem G.** Let `R_T` be any reference weight and `M_T` any model weight, and put
> `Δ_T = log(M_T / R_T)`. Then
>
>     E(γ) + 2 log ⟨exp Δ₂⟩₂ − log ⟨exp Δ₄⟩₄  =  e_M ,                              (1)
>
> the box number of the model, exactly — and the left side does not depend on `R_T` at all.

*Proof.* `⟨exp Δ_T⟩_T = (Σ_V M_T)/(Σ_V R_T)`, so the left side is
`(2 log Σ R₂ − log Σ R₄) + (2 log Σ M₂ − 2 log Σ R₂) − (log Σ M₄ − log Σ R₄) = 2 log Σ M₂ − log Σ M₄`. ∎

> **G1.** Corollary F2 of Review 99 is **withdrawn**. The procedure identifies exactly one number, with no
> freedom whatever, and that number is the box number of the fitted model.
>
> **G2.** The error of the procedure is `e(2b) − e_M`, the box-number error of the model. By (1) and
> Lemma 1 of Review 94, a fit error that is exactly proportional to the volume cancels; only the part that
> is not proportional to the volume survives, and that part is the finite-size structure of the blocked
> weight.
>
> **G3.** The landing reading of Review 97 stays withdrawn — because nothing in the procedure bounds
> `e(2b) − e_M`, and the fit was matched on bulk quantities only, which are exactly the ones that cancel.
>
> **G4.** Corollary F1 of Review 99 stands. The loss is unchanged by any of this, so every loss recorded in
> Reviews 94 and 97 stands, including the 0.953 of Review 94.

The program checks (1) in 432 cases, and checks the independence of the reference in 288 comparisons.

## 3. Why this matters more than a tidy-up

The two readings are not the same, and they point at different work.

* Under Review 99, the measurement was worthless and no fitted action could ever be used. That would have
  ruled out the whole blocking approach to the landing step.
* Under Theorem G, the measurement is a precise statement about an explicit coarse model, and the gap to
  the real thing is one quantity — the model's box-number error — which is a thing one can hope to bound.
  The route is alive; it needs an error bound it has never had.

## 4. How large the error is, in the model

In the Ising ring the blocked weight is **not** pairwise in general (the program's fifth control checks
this), so a pairwise model is a genuine truncation, as the twelve-operator basis is in four dimensions.
Fitting the pairwise model the way the real procedure fits — on a local expectation, here the
nearest-neighbour correlation, over an exact rational grid — and then comparing box numbers:

    R100_G2 ... |fitted_on_a_local_expectation=36|off_by_more_than_one_per_cent=16

**16 of 36 fits are off by more than one per cent in the box number**, having been matched on the local
data. One per cent of the box number is already a quarter of the whole budget `397/10⁴` that Review 93
allows. The error that the procedure cannot see is not a rounding error.

## 5. The record, as it now stands

| Claim | Where | Status |
|---|---|---|
| Theorem E: the loss of Theorem D is the four-slice mean gap | Review 97 §2 | **Proved.** Unaffected throughout |
| Every loss number | Reviews 94, 97 | **Stands.** Review 99 Corollary F1, re-checked here as G4 |
| "The right-hand side of Theorem D lands below 1/25 at β = 2.20 and 2.30" | Review 97 §5 | **Withdrawn**, by G3 |
| "It fails at β = 2.40" | Review 97 §5 | **Withdrawn**, same reason |
| Theorem F: a rescaling moves the model's box number | Review 99 §2 | **Stands** as stated |
| "The box number is not identified by the measurement" | Review 99 F2 | **Withdrawn**, by G1 |
| The procedure returns the box number of the fitted model, exactly | here | **Proved** |
| Three blocking steps give a coarse coupling of zero | Review 99 §4 | **Stands.** Measured, floating point |

## 6. What is needed now

One thing, and it is now sharply posed: **a bound on the box-number error of a truncated local fit.** That
is a statement about how much a local perturbation of a lattice action can move a finite-volume free-energy
difference, and it is the kind of statement a cluster expansion gives — the same tool Review 97 §7 pointed
at for the other route. Until it exists, no fitted action bounds `e(2b)`, and the three routes listed in
Review 99 §5 remain the alternatives.

## 7. Scope

* Theorem G is about any procedure of this shape. It says the procedure is exact about the model and silent
  about the difference.
* Theorem B of Review 89 as a whole, Theorem D of Review 94 for the real blocking, the estimates of
  Reviews 85 to 93 and the laws closed in Review 98 are untouched.
* **Review:** written by an AI and checked by the same AI. No second reviewer, no human review, no external
  review. Both errors corrected in this chain — the overclaim in Review 97 and the overcorrection in
  Review 99 — were the same author's, and both were found by following up a computation rather than by
  review. That is the strongest argument in this project's record for an independent reader.
* **The continuum mass gap is OPEN.**
