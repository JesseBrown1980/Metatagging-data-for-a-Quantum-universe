# Review 110 — The chain assembled, the budget corrected, and the one hypothesis named

> **Corrected by [Review 126](REVIEW126.md), 27 December 2026.** The step divides by 8, not 16, and the two decades of Theorem Z1 are withdrawn: one
> step reaches `10⁻⁷`, two steps `10⁻³²`. Both rest on the remainder Review 112 records as open. The departures
> about double and all still meet the requirement. The text below is as first published.

**Date.** 24 December 2026. **Class.** Correction and composition. **Status.** DRAFT_CHECKED.
**Review level.** Written by an AI and checked by the same AI. No second reviewer, no human review and no
external review are recorded.

## Lemma Z0 — the budget was slightly loose

Reviews 105 to 109 used the threshold `exp(e) ≤ 1 + 1/25`. The registered requirement is
`e(2) ≤ 359/10000`, and

    exp(359/10000)  ≤  1036553/10⁶  <  1 + 1/25 ,

computed from the exponential series with a certified rational tail. **So the threshold that was used was
looser than the requirement, and every cap derived from it was slightly too generous.** Redone with the
correct one:

| quantity | as used (Reviews 105–109) | corrected |
|---|---|---|
| cap per excitation `α` | 4436565/10⁶ | **4244683/10⁶** |
| admissible departure `ε` | 3436565/16000000 ≈ 0.2148 | **3244683/16000000 ≈ 0.2028** |

a tightening of about 5.6%. **Nothing fails.** Review 109's headroom runs from 10⁹ to 10¹⁴ and absorbs
this many times over, as Theorem Z2 below re-checks against the corrected number.

## Theorem Z1 — the strong-coupling region is absorbing

One blocking step takes the suppression `ρ` to at most `ρ⁴/16` times one plus the polymer sum. Inside the
region `ρ ≤ 1/55` that is far below `ρ`, so **each step strictly decreases the suppression and the region
is absorbing.** The contraction is super-exponential — fourth powers:

- from the boundary `1/55`, one step lands below **10⁻⁸**;
- a second step lands below **10⁻³³**.

Exact rationals throughout.

## Theorem Z2 — the corrected budget holds everywhere in the region

The departure is computed at the **boundary** of the region — the worst case inside it — and across it:

| suppression | departure at most | headroom against the corrected requirement |
|---|---|---|
| **1/55 (boundary)** | 4.15×10⁻⁹ | **4.89×10⁷** |
| 1/60 | 7.87×10⁻¹⁰ | 2.58×10⁸ |
| 1/80 | 1.12×10⁻¹⁰ | 1.81×10⁹ |
| 1/120 | 1.23×10⁻¹¹ | 1.64×10¹⁰ |
| 1/200 | 8.74×10⁻¹³ | 2.32×10¹¹ |
| 1/439 | 1.61×10⁻¹⁴ | 1.26×10¹³ |

(Exact rationals over `10³⁰` in the receipt.) The last row reproduces Review 109's figure at the same
coupling, so the two computations agree where they overlap. **Everywhere the machinery converges, the
corrected budget is met with at least seven orders of magnitude to spare.**

## Theorem Z3 — the chain, assembled

Under **one** hypothesis,

> **(H)** some blocking step reaches the region: `ρ_k ≤ 1/55` for some `k`,

every link closes with explicit constants, each one a registered node:

| link | from |
|---|---|
| the departure of the blocked weight from the fitted model is bounded | Review 109 (and Z2 above, at the corrected budget) |
| hence the two-sided eigenvalue comparison holds | Review 104 |
| hence the box-number error is bounded, multiplicatively and sharply | Reviews 102 and 103 |
| hence the box number of the true theory is inside `e(2) ≤ 359/10000` | the registered threshold |
| hence the spectral ratio at that scale, `λ₁ ≤ 0.835 λ₀` | the registered consequence |

and Theorem Z1 says that once (H) holds at one step it holds at every later step, with the margin growing
super-exponentially. The program verifies the arithmetic of the composition.

## What is not claimed

**(H) is not proved here, and nothing here weakens it.** It is the statement that finitely many blocking
steps from the bare coupling reach the strong-coupling region. That is the **remaining physics**, and it
is open — it is of the same difficulty as the long-standing question it belongs to, and this note makes no
progress on it. The honest summary is:

- everything *downstream* of (H) is now proved or computed, with explicit constants and headroom;
- (H) itself is untouched.

Several nodes in the chain also carry their own conditional scopes — `YM4-LANDING-R94` is CONDITIONAL, the
polymer machinery of Review 105 is used rather than reproved, and Review 107 discharges the band structure
for the single-plaquette model and not for the blocked weight. Those caveats stand unchanged.

**The continuum mass gap remains OPEN.** `YM4-LANDING-R94` stays CONDITIONAL and the checked homogeneous
endpoint stays at `β ≤ 17/50`.

## The check

Integers only: no floating point, no division except exact floor division, no square roots, no solver.
`python3 -I -X utf8 close110.py` and the same with `-O` produce byte-identical output, frozen as
`close110.hbp`. Seven negative controls, all rejected: the old threshold claimed tighter; a blocking step
claimed to increase the suppression; the departure measured against the old requirement; a probe claimed
inside the radius when it is outside; the exponential bound used as a lower bound; the region claimed
wider than the radius; and the polymer remainder claimed zero.
