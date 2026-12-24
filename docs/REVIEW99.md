# Review 99 — What a fitted coarse action can and cannot tell you

> **PARTLY CORRECTED BY [REVIEW 100](REVIEW100.md), 24 December 2026.** Theorem F below is a true statement
> about an arbitrary rescaling, but **Corollary F2 — that the box number is not identified — is withdrawn**.
> The fitted weight of Review 97 is a local weight with no constant term, and a constant added to a local
> action is proportional to the volume, hence to the torus height, so it cancels from the box number. By
> Theorem G of Review 100 the procedure returns the box number of the fitted model **exactly**. The landing
> reading of Review 97 stays withdrawn, now because nothing bounds the model's box-number error. Theorem F,
> Corollary F1 and section 4 of this note stand.

**This note corrects Review 97.** Sections 5 and 6 of that note drew a reading from the blocking
measurement — that the right-hand side of Theorem D lands below the threshold at two lattice spacings —
which does not follow from the data it was drawn from. That reading is **withdrawn** here. Theorem E of
Review 97 is proved and is untouched, and so is every number in the loss column of Reviews 94 and 97.

**Status of each claim.** Theorem F and its two corollaries are **proved**, and checked by exact integer
arithmetic in the solvable model of Review 94. The observation in section 4 is **measured** in floating
point, outside the certificate path. No node changes status, the checked homogeneous endpoint stays at
β ≤ 17/50, and the continuum mass gap stays OPEN.

## 1. The gap

Review 97 obtained the coarse action by score matching. Score matching compares gradients of the log weight,
so it determines the action up to an **additive constant**, and the constant is never recovered. That is
usually harmless. It is not harmless here, because the box number is built out of exactly those constants:

    e(2b) = 2 log ∫W₂ − log ∫W₄ .

Two torus heights, two unknown constants, and the quantity of interest is a particular combination of them.

## 2. Theorem F

> **Theorem F.** Let `W_T` be the blocked weight, let `M_T = W_T / n_T` be the coarse model with a positive
> constant `n_T` chosen separately on each torus, and put `Δ_T = log(M_T / R_T)` with `R_T` the reference
> weight at coupling `γ`. Then
>
>     2 log ⟨exp Δ₂⟩₂ − log ⟨exp Δ₄⟩₄  =  e_M − E(γ) ,                               (1)
>
> where `e_M` is the box number of the **model**, and
>
>     e_M − e(2b)  =  log n₄ − 2 log n₂ .                                             (2)

*Proof.* `⟨exp Δ_T⟩_T = (Σ_V M_T)/(Σ_V R_T)`, so the left side of (1) is
`2 log Σ M₂ − log Σ M₄ − (2 log Σ R₂ − log Σ R₄)`, which is (1). Since `Σ M_T = (Σ W_T)/n_T`, (2) follows
from the definition of `e(2b)`. ∎

> **Corollary F1.** The loss of Theorem D — the Jensen term minus the exact term — does not depend on `n₂`
> or `n₄`: both terms shift by `2 log n₂ − log n₄` and the shift cancels.

> **Corollary F2.** `n₂` and `n₄` are not determined by a fitted action, and by (2) they move `e_M` to any
> value whatever. **The box number of the fine theory is not identified by the measurement of Review 97.**

The program checks (1) in 480 model cases, checks (2) in each, and compares 384 pairs of normalisations:
the measured box number differs in **all 384**, while the loss is identical in all 384.

    R99_THEOREM_F ... |cases=480
    R99_NOT_IDENTIFIED ... |comparisons=384|moved=384|agreed=0
    R99_F1 ... |comparisons=384
    R99_CONTROLS rejected=6/6

## 3. What stands and what falls

**Stands.**

* **Theorem E of Review 97** and its three corollaries: the loss of Theorem D is exactly the four-slice mean
  gap. Proved, no measurement involved.
* **Every loss in the tables of Reviews 94 and 97**, by Corollary F1. The loss of 0.953 recorded in
  Review 94 for a heavily smeared blocking, and the growth of the loss with the coarse coupling measured in
  Review 97, are unaffected.
* The observation that the loss at a weakly smeared blocking is small. What that does **not** license is the
  further step to a bound on `e(2b)`.

**Falls.**

* "The right-hand side of Theorem D is 0.0146 ± 0.0051 at β = 2.30, against the threshold 1/25", and the
  same for β = 2.20 — withdrawn. By (1) the number measured was the box number of the fitted coarse model,
  not of the four-dimensional theory, and by (2) it carries an undetermined additive constant.
* "The landing criterion is met at this spacing" — withdrawn.
* "Six blockings give the same exact term, as the identity requires" — the six agree with one another, but
  each carries its own undetermined constant, so the agreement is weaker evidence than Review 97 claimed.
* "It fails at β = 2.40" — withdrawn in the same way. Nothing is established there either.

The frozen target files of Review 97 record the raw numbers, which are what the programs produced and are
not in question. They also carry the reading now withdrawn. They are left byte-identical because the hosted
checks pin them; this note is the correction, and the atlas node for Review 97 is amended to point at it.

## 4. A second reason to doubt the blocking family

Measured in floating point, outside the certificate path. The blocking of Review 97 was repeated with three
steps instead of two, on `32⁴` lattices at `β = 2.45` and `β = 2.50`. Those choices put the coarse lattice
at very nearly the same physical spacing as two steps at `β = 2.30`, where the fitted coarse plaquette
coupling was `0.0407 ± 0.0018`. After three steps it is

    β = 2.45 :  −0.0017 ± 0.0053          β = 2.50 :  −0.0045 ± 0.0043

— zero, with the mean coarse plaquette also consistent with zero. The coarse field is essentially
structureless.

So the coarse coupling of this kernel is set by the **number of steps taken**, not by the physical spacing
reached. A blocking near a fixed point would behave the other way round. Each step of this kernel is
destroying the coupling rather than renormalising it, which is a poor sign for using it to hold a physical
size fixed as the spacing falls — the very thing Theorem B of Review 89 requires. (The two runs were stopped
at a third of their intended length; the couplings above are from 40 configurations each, which is ample for
a number this close to zero but not for the rest of the action.)

## 5. What would close the gap

The missing ingredient is a **normalisation**, not a better fit: some quantity computed on both tori that
fixes `log n₄ − 2 log n₂`. Three routes, none of them attempted here.

1. Measure a ratio of partition functions on the fine lattice directly — by integrating the action in the
   coupling, or by a sequence of overlapping ensembles — and use Lemma 1 to transfer it. This computes
   `e(2b)` outright and makes the blocking unnecessary for that step.
2. Fit the coarse action with a method that determines the constant, rather than score matching.
3. Avoid the constant: bound the coarse box number from the coarse action's own character expansion, which
   is the route Review 97 section 7 recommended and which needs no normalisation at all. This remains the
   better path, and this note strengthens the case for it.

## 6. Scope

* Theorem F is about any method that recovers an action only up to an additive constant. It says nothing
  about whether the box inequality holds; it says the measurement did not test it.
* Theorem B of Review 89 as a whole, Theorem D of Review 94 for the real blocking, the estimates of
  Reviews 85 to 93 and the laws closed in Review 98 are untouched.
* **Review:** written by an AI and checked by the same AI. No second reviewer, no human review, no external
  review. The error corrected here was the same author's, found by following up a measurement rather than by
  review.
* **The continuum mass gap is OPEN.**
