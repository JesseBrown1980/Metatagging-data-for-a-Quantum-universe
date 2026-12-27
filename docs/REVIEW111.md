# Review 111 — The blocking at b = 3, and two routes to a wider radius closed off

> **Corrected by [Review 126](REVIEW126.md), 27 December 2026.** The leading coefficients of Theorem B3 are `ρ_n⁹/(n+1)⁸` and, at side two,
> `ρ_n⁴/(n+1)³`. The departures rise about sixteenfold and all still meet the requirement. The text below is as
> first published.

**Date.** 25 December 2026. **Class.** Convention repair and two negative results. **Status.** DRAFT_CHECKED.
**Review level.** Written by an AI and checked by the same AI. No second reviewer, no human review and no
external review are recorded.

## Why this exists

Review 109 computed the departure for a blocking of side **two**. The rest of the atlas — `YM4-27S`,
`YM4-22` ("power-of-three cutoffs") and the VOL14 family — is built on side **three**, so that computation
could not attach to the node its own chain now points at. This carries it to `b = 3`.

It also tries twice to widen the region where the surface sum converges — the thing that would actually
narrow the open window — and **both attempts fail**. They are recorded here rather than discarded.

## Lemma B1 — the shared-link route is false

The idea: a connected surface of area `A` is connected, so it has at least `A − 1` shared links, and each
shared link contributes a factor `1/(n+1) ≤ 1/2` from the orthogonality of characters. That would give
`|z(X)| ≤ 2(ρ/2)^A`, **halving the expansion parameter and doubling the radius**.

**It is false.** In four dimensions a link lies in exactly six plaquettes, so five of them can meet along
**one** link. Complete enumeration:

| area | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| least shared links | 0 | 1 | **1** | **1** | **1** |
| the argument wanted | 0 | 1 | 2 | 3 | 4 |

A spanning tree of the adjacency graph gives `A − 1` *adjacencies*, but they can all reuse the same link.
The guaranteed gain is one factor of `1/(n+1)` for the whole surface, not one per plaquette — worth a
factor of two overall and **nothing at all** to the radius.

## Lemma B2 — the exact counts tighten the sum but not the radius

The connected animals of area one to five containing a fixed plaquette, enumerated completely:

| area | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| exact | 1 | 20 | 458 | 11132 | **280175** |
| Fuss–Catalan bound | 1 | 20 | 590 | 20540 | 784245 |
| measured ratio | — | 20.0 | 22.9 | 24.3 | **25.2** |

The measured growth is heading for about **25**; the provable bound is **54**. There is a factor of about
two of slack in the radius — **and it cannot be taken.** Putting the exact counts into the sum tightens it
by up to a factor of two at the boundary, but the radius moves from `18452/10⁶` to `18494/10⁶` — **under
one per cent** — because the radius is set by the **tail**, and the tail needs a provable growth constant.
The measured ratios are not one: by supermultiplicativity they are **lower** bounds on the limit, which is
the wrong direction. A rigorous upper bound on a lattice-animal growth constant is a research problem in
its own right.

## Theorem B3 — the blocking at side three

The minimal surface spanning a blocked plaquette of side three is the flat three-by-three patch: **nine
plaquettes, twenty-four links, twelve internal links**, so the leading blocked coefficient is

    ρ_n⁹ / (n+1)¹²        where side two gave     ρ_n⁴ / (n+1)⁴ .

Recomputed with the exact counts of Lemma B2 in the remainder, against the corrected requirement
`3244683/16000000` of Review 110:

| suppression | departure at most | headroom |
|---|---|---|
| 1/60 | 2.79×10⁻²¹ | 7.27×10¹⁹ |
| 1/80 | 1.24×10⁻²² | 1.63×10²¹ |
| 1/120 | 1.90×10⁻²⁴ | 1.07×10²³ |
| 1/200 | 1.06×10⁻²⁶ | 1.91×10²⁵ |
| 1/439 | 3.85×10⁻³⁰ | 5.27×10²⁸ |
| 1/1000 | 9.97×10⁻³⁴ | 2.03×10³² |

(Exact rationals over `10⁶⁰` in the receipt.) Side three is better than side two by ten to twenty orders
of magnitude at every probe, which is what `ρ⁹` against `ρ⁴` should give. A control checks that
directly, at the same probe.

**The computation is now in the atlas's convention and can attach to `YM4-27S`.**

## Corollary B4 — the window, measured

| | |
|---|---|
| the criterion reaches a bare coupling of | `18494/10⁶ ≈ 0.0185` |
| the physical point is | `23/10 = 2.3` |
| the suppression there is at least | `1394932/10⁶ ≈ 1.395` — **above one** |
| the two couplings differ by a factor of about | **124** |

At the physical point the character expansion has no suppression at all, so it is not merely outside the
radius of this criterion — it is outside any criterion of this kind. **Nothing in this review narrows that
window.**

## What is not claimed

**The radius is unchanged.** Both attempts to widen it failed. The `b = 3` recomputation closes a
convention mismatch and improves the numbers enormously, but it **does not advance the open question**,
which is still the window between `β ≈ 0.0185` and `β ≈ 2.3`.

**Every conclusion of Reviews 101 to 110 is unchanged.** `YM4-LANDING-R94` stays CONDITIONAL, the checked
homogeneous endpoint stays at `β ≤ 17/50`, and the continuum mass gap stays **OPEN**.

## The check

Integers only: no floating point, no division except exact floor division, no square roots, no solver.
`python3 -I -X utf8 sharp111.py` and the same with `-O` produce byte-identical output, frozen as
`sharp111.hbp`. Seven negative controls, all rejected: the shared links claimed to be `A − 1`; an animal
count moved; the radius claimed doubled by the exact counts; the side-three patch claimed to be the
side-two one; a probe claimed inside the radius when outside; the side-three departure claimed no smaller
than side two; and the suppression at the physical point claimed below one.
