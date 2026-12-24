# Review 94: the box inequality at small spacing, and where the flow must land (conditional note)

Date: 2026-12-24. Program in [`review94/`](../review94/). Expected output frozen at `cf9ce20` before the import ([targets](REVIEW94-REPLAY-TARGETS.md)). Read [Review 89](REVIEW89.md) first.

| Part | Evidence | Status |
|---|---|---|
| Lemma 1 and Theorem D, and the remark that the exact form is an identity | written proof below | WRITTEN PROOF by one AI; sections 2 and 4 read by one outside AI; no human review |
| The two statements in an exactly solvable model, with six controls | `land94.py`, integers only | MEASURED_PASS |
| How big the box must be, and where the blocked action lands | sampling, outside this repository | MEASURED, not a proof |

**Class: CONDITIONAL NOTE. It proves no case of the hypothesis H(ℓ) and no mass gap. The checked homogeneous endpoint stays at β ≤ 17/50 (Review 72).**

## 1. Short answer

- **What is missing.** One inequality, e ≤ 1/25, for one box of fixed physical size ℓ, at every small lattice spacing (hypothesis H(ℓ) of Review 89).
- **Its size.** ℓ ≈ 2.0/√σ, about 0.9 fm (estimate, supported by measurements at box sizes 2 and 3).
- **Where it has to land.** The inequality can be carried to a coarse lattice with 4 sites per side without loss (Lemma 1). There the proof candidates of Reviews 82 to 93 apply. **Measured:** blocking a lattice at β = 2.25 to 2.35 down to 4 sites per side does land at an effective coupling of 0.31 to 0.63, inside the proved range β ≤ 59/80.
- **What does not work.** Theorem D with Jensen's inequality, as first written, misses the budget by a factor of about 27 (measured). The exact form of the same statement is an identity and proves nothing by itself.
- **What nobody has.** A convergent expansion for the error of the blocked action. That is the core of the problem, and this note does not supply it.

## 2. The statement

The box number is e(s) = 2 log Z(s;(2s)³) − log Z(2s;(2s)³). H(ℓ) asks for e(s_k) ≤ 1/25 along the spacings a_k → 0 used for the continuum limit, with s_k·a_k → ℓ.

Two facts limit how it can be proved.

**No short-distance proof (proved).** If H(ℓ) holds, the gap is at least 1/(5ℓ) (Review 89). So if the continuum theory has a state of finite mass m, then H(ℓ) fails for every ℓ < 1/(5m). Asymptotic freedom alone, which describes small boxes, cannot give it. The box has to reach the confinement scale.

**The existence proof does not supply it.** Its public theorem gives limits of normalized moments on symmetric tori. H(ℓ) needs a ratio of partition functions on tori with sides ℓ and 2ℓ. A keyword search of the source found no such statement; I have not read all of it.

## 3. How big the box must be

**Estimate.** The excited part P of the heat trace must be at most about 1/50. Adding up winding strings (Nambu–Goto) and the lightest glueballs, with SU(2) data from memory, m(0⁺⁺) ≈ 3.8√σ and m(2⁺⁺) ≈ 5.5√σ:

| ℓ·√σ | Strings | Glueballs | e, about |
|---|---|---|---|
| 1.6 | 0.115 | 0.036 | 0.28 |
| 1.8 | 0.036 | 0.018 | 0.10 |
| **2.0** | 0.0095 | 0.0086 | **0.036** |
| 2.2 | 0.002 | 0.004 | 0.013 |

**Measured on small boxes** (sampling; errors are statistical; the integration starts at β = 0.8 and 1.5, where e is counted as zero):

| β | 1.2 | 1.3 | 1.4 | 1.5 | 1.6 |
|---|---|---|---|---|---|
| e(2) | 0.020 ± 0.002 | 0.038 ± 0.003 | 0.070 ± 0.003 | 0.129 ± 0.004 | 0.245 ± 0.004 |

| β | 1.8 | 1.9 | 2.0 | 2.1 |
|---|---|---|---|---|
| e(3) | 0.024 ± 0.012 | 0.053 ± 0.015 | 0.118 ± 0.019 | 0.534 ± 0.023 |

Both sizes cross 1/25 at a physical size of about 2.1 to 2.2 in units of 1/√σ, and the continuum estimate gives 2.0. They agree within about 10 %. This supports H(ℓ) with ℓ ≈ 2.0 to 2.2 in these units. It is evidence from coarse lattices, not a proof.

**Correction.** Reviews 91 and 93 said that the box of side 2 ends near β = 0.9. That is the end of our *route* through lattices of side 2. The box number e(2) itself stays below its threshold up to about β = 1.3. Both repositories were corrected on 24 December.

## 4. Carrying the inequality to a coarse lattice

Take s = 2b. Block the fine lattice with sides (Tb)×(4b)³, T = 2 or 4, to a coarse one with T×4³ sites. The blocking kernel k(U,V) ≥ 0 satisfies ∫k(U,V)dV = 1. The blocked weight is W_T(V) = ∫k(U,V)·exp(β·Σ½Tr U_p)dU.

**Lemma 1 (proved).** e(2b) = 2 log ∫W₂ − log ∫W₄. *Proof.* Blocking keeps each integral: ∫W_T dV = Z(Tb;(4b)³). ∎

The blocked weight need not be reflection positive. Positivity is used only on the fine lattice, in Review 89.

**Theorem D (landing criterion, proved).** Let γ ≤ 59/80, let ⟨·⟩_T be the Wilson measure with coupling γ on T×4³, and let E(γ) be a proved bound for e(2) at coupling γ. Assume W_T(V) > 0 for every V, which holds for every strictly positive kernel and for decimation along disjoint coarse links. For any constant c put Δ_T = log W_T − γ·Σ½Tr V_p − cT. Then

 e(2b) ≤ E(γ) + 2 log⟨exp Δ₂⟩₂ − ⟨Δ₄⟩₄.

So if the right side is at most 1/25 for all large b along the couplings of a continuum limit, H(ℓ) holds and the gap is at least 1/(5ℓ).

*Proof.* ∫W₂ = e^{2c}·Z_γ(2;4³)·⟨exp Δ₂⟩₂. By Jensen, ∫W₄ ≥ e^{4c}·Z_γ(4;4³)·exp⟨Δ₄⟩₄. The constants cancel in 2 log ∫W₂ − log ∫W₄. ∎

**Two conditions for use.** W_T > 0 makes log W_T finite, as assumed. And the kernel has to be local and translation covariant with a fine stencil smaller than b, or it wraps the short periodic direction at T = 2 and the bulk terms of the two sides stop matching.

**Remark (important).** The same statement without Jensen,

 e(2b) = E(γ) − [E(γ) − e_γ(2)] + 2 log⟨exp Δ₂⟩₂ − log⟨exp Δ₄⟩₄,

is an **identity**, not an inequality: both sides only restate ∫W₂ and ∫W₄. It therefore proves nothing on its own, and a measurement of its right side is a statement about the model, not a step of a proof. **All the work is a convergent expansion for 2 log⟨exp Δ₂⟩₂ − log⟨exp Δ₄⟩₄.** Jensen is one way to get an inequality out of it; section 5 shows that this particular way is far too lossy.

**The room that is left (computed).** E(γ) from the programs of Reviews 82 to 93, at single couplings; both programs agree to the digits shown.

| γ | E(γ) | Left for the errors |
|---|---|---|
| 1/2 | 0.0009 | 0.039 |
| 3/5 | 0.0044 | 0.036 |
| 13/20 | 0.0094 | 0.031 |
| 7/10 | 0.0207 | 0.019 |

**This is what the β number is good for.** It is not a step towards β = 5/2. It is the place where the flow from small spacing has to land. A landing near γ = 3/5 leaves almost the whole budget.

## 5. Where the flow lands (measured)

Fine SU(2) fields were produced at several couplings and blocked to a lattice with 4 sites per side: 8⁴ → 4⁴ in one step, and 16⁴ → 4⁴ in two steps. The blocking map multiplies the links along a straight line, after a number of smearing steps. The coarse action was then fitted by score matching over 12 terms: plaquettes in three representations, 1×2 rectangles, chairs, parallelograms, 2×2 squares, two products of two plaquettes, and a winding line.

| Fine β | Steps | Smearings | Effective plaquette coupling γ | Share of the action not explained by the plaquette term |
|---|---|---|---|---|
| 2.25 | 2 | 1 | 0.313 ± 0.002 | 1.8 % |
| **2.30** | **2** | **1** | **0.452 ± 0.002** | **3.6 %** |
| 2.35 | 2 | 1 | 0.626 ± 0.002 | 6.0 % |
| 2.30 | 2 | 0 | 0.019 ± 0.001 | 23 % |
| 2.30 | 2 | 2 | 1.223 ± 0.002 | 12 % |
| 1.90 | 1 | 1 | 0.626 ± 0.001 | 2.8 % |

**The landing works.** With one smearing step the blocked coupling falls inside the proved range β ≤ 59/80 for every fine coupling tried, and the number of smearings tunes where it lands. The largest extra term is a product of two plaquettes sharing an edge (0.030 at β = 2.30), then the 1×2 rectangle (−0.025) and the adjoint plaquette (−0.027).

**Jensen fails.** On the coarse 2×4³ torus, with the fitted γ as reference:

| Case | Variance of Δ₂ | 2 log⟨exp Δ₂⟩₂ − ⟨Δ₄⟩₄ | Budget |
|---|---|---|---|
| β = 2.30, two steps, γ = 0.452 | 0.95 | **0.953 ± 0.006** | 0.035 |
| β = 1.90, one step, γ = 0.626 | 1.09 | **1.095 ± 0.004** | 0.035 |
| β = 2.30, two steps, γ = 0.626 (wrong reference) | 5.28 | 5.726 ± 0.031 | 0.035 |

So the simple form of Theorem D misses by a factor of about 27, and the loss is the full variance of Δ₂, as predicted: Jensen throws away a cancellation that occurs between T = 2 and T = 4.

**The exact difference is small.** The same quantity with log⟨exp Δ₄⟩₄ in place of ⟨Δ₄⟩₄:

| Case | 2 log⟨exp Δ₂⟩₂ − log⟨exp Δ₄⟩₄ |
|---|---|
| β = 2.30, two steps, γ = 0.452 | 0.004 ± 0.005 |
| β = 1.90, one step, γ = 0.626 | −0.005 ± 0.006 |

Both are consistent with zero and well inside the budget. By the remark in section 4 this is **not** a proof of anything; it says that the blocked measure is close to the Wilson measure at the fitted coupling in exactly the combination that matters, which is what a cluster expansion would have to establish.

**What the measurement does not do.** The lattices used here are smaller than the ones H(ℓ) needs, and the physical size, the spacing sequence and the block size are not matched to each other. The measurement tests the landing, not the hypothesis.

## 6. The three parts

| Part | Content | Status |
|---|---|---|
| **U** | From spacing 0 to a weak but fixed coupling | the outside existence proof works in this region; its constants are not explicit |
| **M** | From weak coupling to γ ≈ 3/5, as a convergent expansion | **OPEN. No method is known, here or elsewhere that I know of** |
| **S** | Box bound at γ ≤ 59/80 | proof candidate (Reviews 82 to 93), second reviewer still missing |

At one loop, each halving of the spacing raises β by about 0.26. Part M therefore has about 30 halvings if weak-coupling control began at β = 10, and tens of thousands if it began at β = 10⁴, as in our own one-step estimates.

## 7. Checks

| Check | Result |
|---|---|
| Lemma 1 in an exactly solvable model (Ising ring, T·b sites blocked to T, integers only), 96 cases | blocking keeps the partition function exactly |
| The Jensen step by weighted arithmetic–geometric means with the reference weights, exact integer comparison, 192 cases | holds; 190 strict, 2 equalities (uniform kernel) |
| The exact form, 144 cases | holds as an identity, as the remark says |
| Six deliberate changes (kernel normalisation, a missing kernel factor, the wrong ring length, a kernel that is not nonnegative, the reversed step, the wrong box size) | all rejected |
| Normal and `-O` output | identical |
| E(γ) table | both programs of Review 93 agree |

The model has no gauge group and says nothing about SU(2); it tests the two statements, which do not use the group.

## 8. Next steps

1. **A cluster expansion for Δ.** Bound 2 log⟨exp Δ₂⟩₂ − log⟨exp Δ₄⟩₄ by polymer activities, so that the bulk terms cancel between T = 2 and T = 4 and only the terms that wrap the short direction remain. This is the real work, and it may fail.
2. **Extend part S to the measured terms.** The bounds of Reviews 82 to 93 use positive plaquette weights with nonnegative coefficients. The adjoint and the two-plaquette terms measured in section 5 have the wrong sign for that argument, so either the blocking map is tuned to remove them, or the bounds have to admit them.
3. **A machine-checked core.** Lemmas 1 to 3 of Review 82 are short inequalities. Formalizing them would answer the missing second reviewer for the part of the chain that everything else rests on.
4. **A documented human review** of Reviews 88 to 93.

## 9. Limits

- Sections 2 and 4 are short proofs, read by their author and, for sections 2 and 4, by one outside AI. Moving a finite-size quantity to a coarse lattice is a standard renormalisation-group idea; I claim no priority.
- Section 5 is sampling with a fitted action. Score matching gives the couplings of the best fit in the chosen family, not the true blocked action, which has infinitely many terms.
- Outside work with the same aim, of which I have read abstracts or summaries only: preprint 202611.1282 (version 5, December 2026) reduces the gap to one inequality between two finite tori at one physical scale; arXiv 2612.30552 gives a conditional theorem on persistence of a gap; arXiv 2612.06189 proposes tensor renormalisation-group computations to follow the gap towards weak coupling, with error control as future work.
- **The hypothesis H(ℓ) and the continuum mass gap are OPEN.** Nothing here changes the checked homogeneous endpoint β ≤ 17/50.
