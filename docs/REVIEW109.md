# Review 109 — The computation carried to the four-dimensional blocking

> **Corrected by [Review 126](REVIEW126.md), 27 December 2026.** The leading coefficient of Theorem Y4 is `ρ_n⁴/(n+1)³`, not `ρ_n⁴/(n+1)⁴`. The
> departures about double and all still meet the requirement. The text below is as first published.

**Date.** 24 December 2026. **Class.** The four-dimensional computation. **Status.** DRAFT_CHECKED.
**Review level.** Written by an AI and checked by the same AI. No second reviewer, no human review and no
external review are recorded.

## What this is

Review 108 computed the one-plaquette departure exactly for decimation along **one** direction, and said
plainly that the four-dimensional blocking of the Wilson action was not computed. This note does the
four-dimensional geometry and the convergence that the same computation needs there, and then computes the
departure.

## Lemma Y1 — the geometry

On the four-dimensional hypercubic lattice: a plaquette has four links, **every link lies in exactly six
plaquettes**, and a plaquette meets **exactly twenty** others through a shared link. The minimal surface
spanning a blocked plaquette of side two is the flat two-by-two patch: **four plaquettes, twelve links,
four internal links**. All by exact enumeration on a side-6 torus (7776 plaquettes, 5184 links).

## Lemma Y2 — the surface count

The number of connected plaquette animals of area `A` containing a fixed plaquette is at most the
Fuss–Catalan number `binom(20A, A)/(19A + 1)`, an integer. Certified by enumerating **every** animal up to
area four:

| area | enumerated | bound |
|---|---|---|
| 1 | 1 | 1 |
| 2 | 20 | 20 |
| 3 | 458 | 590 |
| 4 | 11132 | 20540 |

## Theorem Y3 — convergence

`F(A+1)/F(A)` is bounded by `20²⁰/19¹⁹`, which rounds up to **54**, so the tail of the surface sum is
geometric. At the model's own suppression `ρ = 1/439` the polymer sum is at most `2390/10⁶ ≈ 0.0024`. The
largest suppression for which it stays below one half is `18425/10⁶ ≈ 1/54.3`, so the model sits inside by
a factor of **8**.

The program also certifies that `ρ₁(b) ≤ b` at every coupling used, so taking the coupling itself in place
of the suppression is conservative.

## Theorem Y4 — the four-dimensional departure

The minimal surface gives the leading blocked coefficient `ρ_n⁴/(n+1)⁴` — four plaquettes, four internal
links — which reduces to Review 108's `ρ_n²/(n+1)` when the surface is one internal link wide. The
non-minimal surfaces are bounded by the polymer sum of Theorem Y3. Fit by matching `ρ_1` and compute the
departure as Review 108 did, every ratio a certified interval.

| fine coupling | fitted coarse coupling | departure at most | headroom |
|---|---|---|---|
| 1/1000 | 6.24×10⁻¹⁴ | 2.55×10⁻¹⁶ | 8.4×10¹⁴ |
| 1/500 | 9.98×10⁻¹³ | 8.34×10⁻¹⁵ | 2.6×10¹³ |
| 1/439 | 1.68×10⁻¹² | 1.61×10⁻¹⁴ | 1.3×10¹³ |
| 1/200 | 3.88×10⁻¹¹ | 8.74×10⁻¹³ | 2.5×10¹¹ |
| 1/100 | 6.17×10⁻¹⁰ | 3.26×10⁻¹¹ | 6.6×10⁹ |

(The receipt carries these as exact rationals over `10³⁰`.) The requirement from Reviews 105 and 106 is
`ε ≤ 3436565/16000000 ≈ 0.2148`. **It is met at every coupling, by between 6.6 billion and 840 trillion**,
and that is asserted in the program, not printed.

Blocking in four dimensions crushes the coupling — the fitted coarse coupling is the fourth power of the
fine one — which is why the departure is so far inside the budget.

## What is not claimed

- **The convergence criterion is sufficient and crude.** The Fuss–Catalan count with degree 20 certifies
  only couplings below about `1/54`. The true strong-coupling radius is larger. So this computation covers
  the **strong-coupling regime** — which is where the blocked theory lives once its box number is small,
  and is exactly the regime Reviews 105 and 106 assume — and **not** `β ≈ 2.3`.
- **The polymer machinery is used, not reproved.** That the strong-coupling expansion of the blocked
  weight *is* a convergent sum over connected surfaces once the criterion holds is the standard
  Kotecký–Preiss argument laid out in Review 105. What is new here is that its criterion is **checked for
  the four-dimensional geometry at the model's own coupling**, and that the departure is then a computed
  number.
- **This does not reach the continuum.** The chain still has to get from the bare coupling down into this
  regime. **The continuum mass gap remains OPEN.**

**Every conclusion of Reviews 101 to 108 is unchanged.** `YM4-LANDING-R94` stays CONDITIONAL and the
checked homogeneous endpoint stays at `β ≤ 17/50`.

## The check

Integers only: no floating point, no division except exact floor division, no square roots, no solver.
`python3 -I -X utf8 four109.py` and the same with `-O` produce byte-identical output, frozen as
`four109.hbp`. Seven negative controls, all rejected: the degree claimed lower; the patch claimed to have
no internal links; the Fuss–Catalan bound claimed below the enumeration; the polymer series claimed
convergent outside its radius; the departure claimed small with the model left at the fine coupling; the
remainder claimed zero; and the character truncation claimed exact.
