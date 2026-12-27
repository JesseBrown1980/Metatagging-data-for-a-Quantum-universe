# Review 112 — the coupling convention of Corollary B4, and Lemma B1 repaired

> **Corrected by [Review 126](REVIEW126.md), 27 December 2026.** Section 5 says the leading `ρ⁹/(n+1)¹²` of Review 111 stands. It does not: the exponent
> is 8. The open remainder recorded here is partly answered by [Review 127](REVIEW127.md): bounded for the whole
> weight at `β ≤ 1/15`, impossible as one relative error for every representation, and undecided for the 16 in
> use.

**Class: correction.** It takes nothing back from Lemma B2 or Theorem B3 of Review 111, from Review 110
or from anything earlier, and it closes nothing. **The error corrected here was found by an adversarial
agent review, not by the author of Review 111.**

**Status of each claim.** C1, C2 and C3 are **computed** by exact integer arithmetic. No node changes
status, Review 94 stays CONDITIONAL, the checked homogeneous endpoint stays at β ≤ 17/50, and the
continuum mass gap stays OPEN.

## 1. C1 — the physical coupling was never halved

Section 1 of Review 93 fixes the convention for the whole chain:

> SU(2), four dimensions, weight `exp(β·½Tr U)` per plaquette.

Reviews 85, 88, 90, 91 and 93 all use it. The character expansion in `sharp111.py` expands
`exp(b·χ₁)` with `χ₁ = Tr U`, so its parameter is `b = β/2`. Corollary B4 passed the Wilson coupling
`23/10` into that expansion directly, and therefore evaluated the theory at **β = 23/5**, not at the
physical point.

This is not a loose constant. It is the wrong point in the theory.

## 2. C2 — the suppression at the physical point is below one

| | Review 111 | corrected |
|---|---|---|
| coupling actually evaluated | `46/10` | `23/10` |
| suppression at level one | `1394932/10⁶` | **`958558/10⁶`** |
| above one? | yes | **no** |
| window to the criterion `18494/10⁶` | 124 | **62** |

Two sentences of Review 111 are **withdrawn**: that the suppression at the physical point exceeds one,
and that "at the physical point the character expansion has no suppression at all". There *is*
suppression at the physical point. It is weak — about four per cent — but it is there, and the
criterion fails at that coupling for a quantitative reason rather than a qualitative one.

Review 111's own assertion `need(phys[0] > phys[1], ...)` **fails** at the corrected coupling: the
program as frozen would abort rather than print. A control here certifies exactly that.

The window is halved, and that is the only direction this moves: the gap between where the criterion
reaches and where the physics lives is a factor of **62**, not 124. It is still open and nothing here
narrows it.

## 3. C3 — Lemma B1 is weakened, not closed

Lemma B1 of Review 111 concluded that the shared-link route "gives nothing at all" to the radius. The
refutation it rests on is correct: the argument wanted `A−1` shared links in a connected animal of area
`A`, and the enumerated minima are `0, 1, 1, 1, 1`. Six plaquettes really do meet along a single link —
the six carrying one fixed link form a connected animal of area six with exactly **one** shared link,
exhibited here directly.

But "the least is one" does not stay true as the area grows. One shared link joins at most six
plaquettes, so it can reduce the number of connected pieces by at most five. A connected animal of area
`A` therefore has at least

    ceil((A − 1) / 5)

shared links, which is `1` up to area six and **`2` from area seven**. From there a per-plaquette
factor does survive, and the route gives something.

**The radius is not recomputed here.** To turn that factor into a radius it would have to pass through
the polymer remainder, which Review 111 uses as a *relative* error on the minimal surface without
deriving it anywhere. That derivation is recorded as **open** rather than assumed. A correction is not
the place to build a new claim on an underived step.

## 4. What this correction leaves open

* the polymer remainder as a relative error — **not derived**;
* the radius gain from the forced shared links — **not computed**;
* the window between the criterion and the physical point — **still open, at a factor of 62**.

## 5. Scope

* Lemma B2 of Review 111 (the exact animal counts `1, 20, 458, 11132, 280175`, the radius `18494/10⁶`)
  **stands**, and was independently reconfirmed by a separate rebuild of the 4D geometry.
* Theorem B3 of Review 111 (the side-three surface 9/24/12, the leading `ρ⁹/(n+1)¹²`, the departures)
  **stands**.
* Every conclusion of Reviews 101 to 110 is **unchanged**.
* Theorem B of Review 89 as a whole, Theorem D of Review 94 for the real blocking, and the estimates of
  Reviews 85 to 93 remain outside any machine check, as before.
* Written by an AI and checked by the same AI; the error it corrects was found by a different AI reading
  the work cold. **No second reviewer, no human review and no external review are recorded.**
