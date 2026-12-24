# Review 97 — What the landing step costs, exactly, and where it lands

> **CORRECTED BY [REVIEW 99](REVIEW99.md), 24 December 2026.** Sections 5 and 6 below measure the coarse
> action by score matching, which determines an action only up to an additive constant on each torus. The
> box number is built out of exactly those constants, so what those sections measure is the box number of
> the **fitted model**, not of the four-dimensional theory — exactly so, by Theorem G of
> [Review 100](REVIEW100.md), which also withdraws part of Review 99's reasoning. **The reading that the right-hand side of
> Theorem D lands below the threshold at β = 2.20 and β = 2.30, and fails at β = 2.40, is withdrawn.**
> Theorem E of sections 1 to 4 is proved and is untouched; and by Corollary F1 of Review 99 every number in
> the loss column below stands, the shift cancelling in the difference. The tables are left as they were:
> they are the raw numbers, which are not in question.

**Status of each claim.** Theorem E and its three corollaries are **proved**. The identity in section 1 is
**proved** and was stated as a remark in Review 94. The bound on the reference term in section 3 is
**proved**, by a program already in the repository (Review 82). Everything in sections 5 and 6 is
**measured** in floating point, outside the certificate path, and is not part of any proof. The reading in
section 7 is **claimed**. No node changes status; the checked homogeneous endpoint stays at β ≤ 17/50 and
the continuum mass gap stays OPEN.

## 1. The identity the landing rests on

Fix a block size `b`, a blocking kernel that is non‑negative and sums to one over the coarse variable, and a
coarse reference weight `R_T(V) = exp(γ S(V))`, where `S` is the sum of `½ Tr V_p` over the plaquettes of the
coarse torus with `T` slices and `4³` sites. Write `W_T(V)` for the blocked weight and `Δ_T = log W_T − γ S`.

Lemma 1 of Review 94 says blocking keeps every partition function, so `∫ W_T = Z(Tb; (4b)³)`. Dividing and
multiplying by `Σ_V R_T(V)` turns the definition of the box number into

    e(2b) = E(γ) + 2 log ⟨exp Δ₂⟩₂ − log ⟨exp Δ₄⟩₄ ,                                  (1)

with `⟨·⟩_T` the reference measure on the `T`‑slice torus and `E(γ) = 2 log Σ R₂ − log Σ R₄` the box number
of the reference. This is an **identity**: it holds for every `γ` and every normalised kernel, and alone it
proves nothing. Theorem D of Review 94 turns it into an inequality by replacing `log ⟨exp Δ₄⟩₄` with the
smaller `⟨Δ₄⟩₄`.

## 2. Theorem E

> **Theorem E.** The amount by which the right‑hand side of Theorem D exceeds the true value of `e(2b)` is
>
>     L = log ⟨exp Δ₄⟩₄ − ⟨Δ₄⟩₄ ,
>
> the gap between the arithmetic and the geometric mean of `W₄ / R₄` in the reference measure on the
> **four‑slice** torus. Nothing else is lost.

*Proof.* Subtract Theorem D's right‑hand side from (1). Every term cancels except the one displayed; the two
means are `⟨exp Δ₄⟩₄` and `exp ⟨Δ₄⟩₄`. ∎

> **E1.** The two‑slice torus contributes nothing to the loss: Theorem D uses `⟨exp Δ₂⟩₂` exactly, as it
> stands in (1).
>
> **E2.** Adding a constant to `Δ` does not change `L`; both means move by the same factor. The constant
> `c_T` of Review 94, and any overall normalisation of the reference weight, are therefore powerless here.
>
> **E3.** `L = 0` exactly when `W₄ / R₄` is the same on every coarse configuration, and `L > 0` otherwise.

Each is one line from (1) and the inequality between the two means.

This sharpens the reading in the outside audit of Review 94, which put the loss down to an uncancelled
`Var₂(Δ₂)` on the two‑slice torus. By E1 the two‑slice torus is not where the loss is. The loss is the
four‑slice mean gap, which for small fluctuations is close to `½ Var₄(Δ₄)`.

## 3. The reference term is already bounded

Theorem D's right‑hand side is `E(γ) + L + e(2b)`, so the whole budget is `E(γ) + L ≤ 1/25` once `e(2b)`
itself is what we want to bound. The first cell of `half82.py`, which has been in the repository since
Review 82 and is replayed by its test, states

    for every γ in (0, 1/4] :   exp(e(2)) − 1 ≤ 435507 / 10⁹ ,   hence   E(γ) ≤ 436 / 10⁶ .

So for any blocking whose coarse plaquette coupling comes out at `1/4` or below, the reference term costs at
most four parts in ten thousand and essentially the whole threshold `1/25 = 400/10⁴` is left for `L`. This is
a proved statement; it needs no new work.

## 4. The program

`gap97.py` checks Theorem E and E1–E3 by exact integer arithmetic in the solvable model of Review 94 — an
Ising ring of `T·b` sites blocked to a ring of `T` sites. Geometric means are irrational roots and are never
formed: every comparison raises both sides to the power “sum of the weights” and compares integers.

    R97_IDENTITY  ... |cases=96|routes=2
    R97_E_THEOREM ... |cases=96|equalities=1|strict=95
    R97_E1 / R97_E2 shifts=8 / R97_E3 zeros=12
    R97_LOSS over_one_per_cent=93|over_one_tenth=82|over_a_factor_of_two=0
    R97_CONTROLS rejected=6/6

The loss is computed twice by different routes — once as the ratio of Theorem D's bound to the true value,
using both tori, and once as the four‑slice mean gap, using the tall torus alone — and the two agree in all
96 cases. Six controls, among them an unnormalised kernel and a reference weight that is not positive, are
refused. The model is not Yang–Mills and its counts are not evidence about the real blocking; they show only
that the quantity Theorem E isolates is not small by accident.

## 5. The measurement

Fine lattice `16⁴` at `β = 2.30`, blocked twice to `4⁴` by projected APE smearing, `proj((1−α)U + (α/6)·staples)`,
followed by decimation. The kernel is a delta function on the projected product, so it is non‑negative and
sums to one, as Lemma 1 asks; its stencil reaches one fine link per step, smaller than the block size `b = 2`
of that step. The coarse action is fitted by score matching in a basis of twelve loop operators, and the
reference coupling `γ` is taken to be the fitted plaquette coupling, so the plaquette term cancels out of `Δ`.
960 blocked configurations; 100 000 reference configurations on each of the two tori; errors by jackknife over
both ensembles, with the uncertainty of the fitted couplings propagated.

| blocking | coarse coupling γ | Jensen term `2log⟨expΔ₂⟩₂ − ⟨Δ₄⟩₄` | exact term (same with `log⟨expΔ₄⟩₄`) | loss `L` |
|---|---|---|---|---|
| one smearing, α = 0.1 | 0.0407 ± 0.0018 | **0.0142 ± 0.0051** | 0.0015 ± 0.0013 | 0.0127 ± 0.0053 |
| one smearing, α = 0.2 | 0.0803 ± 0.0019 | 0.0370 ± 0.0096 | −0.0007 ± 0.0022 | 0.0377 ± 0.0098 |
| one smearing, α = 0.3 | 0.1527 ± 0.0019 | 0.1603 ± 0.0185 | 0.0023 ± 0.0038 | 0.1580 ± 0.0189 |
| two smearings, α = 0.2 | 0.2169 ± 0.0020 | 0.3512 ± 0.0256 | 0.0061 ± 0.0046 | 0.3451 ± 0.0260 |
| one smearing, α = 0.45 | 0.3371 ± 0.0021 | 0.8604 ± 0.0406 | −0.0036 ± 0.0094 | 0.8639 ± 0.0417 |
| one smearing, α = 0.6 | 0.5640 ± 0.0037 | 3.8921 ± 0.1820 | 0.0707 ± 0.0886 | 3.8214 ± 0.2024 |

Every coarse coupling in the first four rows is below `1/4`, so section 3 applies there and Theorem D's
right‑hand side is at most `436/10⁶` plus the third column. For the first row that is **0.0146 ± 0.0051**,
against the threshold `1/25 = 0.04`. For the second it is `0.0374 ± 0.0096`, which straddles the threshold.
The rest fail, the last by a factor of nearly a hundred.

**The fourth column is the same in every row; the third is not.** Six blockings, six different kernels, six
reference couplings spread over a factor of fourteen, and six Jensen terms spread over a factor of 270 — yet
the exact term, which by the identity (1) must be the same number for all of them, is consistent with a
single value near 0.002 in all six, each within about one standard error. That is the identity of section 1
tested on the real four‑dimensional theory rather than on the model, and it passes. What varies from row to
row is only the quality of the reference, which is exactly what Theorem E says the loss measures.

Two checks on the truncated basis.

* **The Jensen term settles.** Growing the basis one operator at a time, in the order that raises the
  explained score most, the term rises 0.0000, 0.0026, 0.0082, 0.0106, 0.0127, 0.0135, 0.0140, 0.0141,
  0.0142, and then does not move in the last three places over the final three operators. The same happens
  at α = 0.2. This is evidence of convergence in that family of operators, not a bound on what lies outside
  it.
* **The fitted action reproduces the blocked ensemble.** Sampling the reference at `γ` and reweighting by
  `exp Δ`, all twelve operator means agree with the blocked ensemble's own means to within 0.2 of their
  error, and the reweighting keeps an effective sample size of 97 496 out of 100 000 — which is itself a
  statement that `Δ` is small.

### The same blocking at other lattice spacings

*Measured after the targets of this repository were frozen. These five rows are frozen instead in `docs/certificate-atlas/TARGETS-YM4-R97-20261224.md` of the four-dimensional repository, together with the rest of Review 97.*

The blocking above was repeated at `β = 2.20` and `β = 2.40`, which move the physical size of the box without
changing the number of blocking steps: the coarse spacing is four fine spacings in every case, so a larger `β`
is a smaller box.

| fine coupling | smearing | coarse coupling γ | Jensen term | exact term |
|---|---|---|---|---|
| 2.20 | α = 0.1 | 0.0094 ± 0.0017 | 0.0063 ± 0.0031 | −0.0002 ± 0.0008 |
| 2.20 | α = 0.15 | 0.0153 ± 0.0016 | 0.0053 ± 0.0031 | −0.0003 ± 0.0008 |
| 2.30 | α = 0.1 | 0.0407 ± 0.0018 | 0.0142 ± 0.0051 | 0.0015 ± 0.0013 |
| 2.40 | α = 0.1 | 0.0934 ± 0.0020 | 0.1411 ± 0.0238 | 0.0002 ± 0.0028 |
| 2.40 | α = 0.15 | 0.1284 ± 0.0020 | 0.3082 ± 0.0345 | −0.0054 ± 0.0045 |

Two things to read off. First, the route lands at `β = 2.20` and `β = 2.30` and **fails at `β = 2.40`**, where
the Jensen term is three and a half times the threshold. Second, the exact term is consistent with zero at
`β = 2.40` as well, so what fails there is the reference, not the physics: the true box number is still far
below the threshold at that size, and Theorem D can no longer see it.

Third, and against the simplest guess: the Jensen term is **not** a function of the coarse coupling alone. At
`β = 2.30` a coarse coupling of 0.0803 costs 0.0370, while at `β = 2.40` a coarse coupling of 0.0934 — only
16 per cent larger — costs 0.1411. The quality of the reference depends on the blocking and on the fine
coupling, not only on the number the fit returns.

## 6. What the measured numbers say about the box

The box being tested has a temporal extent of 8 fine spacings and a spatial extent of 16. Earlier
exploration in this project put the box size needed for the threshold at roughly 2.0–2.2 in units of the
inverse square root of the string tension; at `β = 2.30` the temporal extent above is near 3 in the same
units, so it sits on the safe side, and the measured exact term — consistent with zero in every row — says
the true box number there is far below the threshold, as that reading predicts.

## 7. What this changes, and what it does not

**Claimed.** The failure recorded in Review 94 — a Jensen cost of 0.953 against a budget of 0.035 — was a
property of the blocking chosen there, not of the method. That run used a strongly smeared blocking with a
coarse coupling near 0.45 to 0.63. Theorem E says the loss is the four‑slice mean gap, and the table shows
that gap growing steeply with the coarse coupling; section 3 says the reference term is free below `γ = 1/4`.
Moving to a weakly smeared blocking puts the whole budget where the gap is small, and at `β = 2.30` the
right‑hand side of Theorem D comes out at about a third of the threshold. The route is not uniformly
available, though: with the same blocking it already fails at `β = 2.40`.

**Not established.** The hypothesis of Theorem B of Review 89 is the box inequality at one physical size for
**all** small spacings. One spacing is not all spacings, and holding the physical size fixed as the spacing
falls means adding blocking steps, which this measurement does not do: the three fine couplings here keep the
number of steps fixed, so they test three different box sizes rather than one box size at three spacings.
That the route already fails at `β = 2.40` with this blocking is the clearest sign that the step which has
to be made uniform has not been made at all. Nothing here is proved: the table is
floating point, the operator basis is finite, and the fit is statistical. The open problem has moved, not
closed — from the size of the Jensen loss to uniformity in the lattice spacing at fixed physical size, which
is the hard part of any renormalisation‑group proof and is untouched.

**Still open, unchanged.** Theorem B as a whole; Theorem D as a statement about the real blocking, including
the positivity of `W_T` for that kernel; the specific estimates of Reviews 85 to 93; proofs for M3, M4 and M5
of Review 96; and a documented independent review of Reviews 88 to 97.
