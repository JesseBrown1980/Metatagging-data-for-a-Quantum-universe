# Review 107 — The grading is the character grading of SU(2), and its hypotheses hold

**Date.** 24 December 2026. **Class.** Discharge of structural hypotheses. **Status.** DRAFT_CHECKED.
**Review level.** Written by an AI and checked by the same AI. No second reviewer, no human review and no
external review are recorded.

## What this is

Review 106 proved the per-excitation bound from three hypotheses about an abstract graded space: a band
structure (B1), and two bounds (A1), (A2) saying the perturbation is small per level and finite-range in
the level. **This note supplies the grading for SU(2) and discharges the structural part of all three.**

The grading is the **character grading**. By Peter–Weyl the functions on one link decompose into the
irreducible representations of SU(2); a link carrying spin `j` is given the integer `n = 2j`; and the
**level** of a state is the total flux, the sum of `n` over the links of the slice. The vacuum is every
link at `n = 0`.

## Lemma W1 — a plaquette moves the level by at most four

A plaquette operator multiplies each of its four links by the fundamental, and the fusion rule of SU(2) is

    n ⊗ 1 = (n−1) ⊕ (n+1)   for n ≥ 1,      0 ⊗ 1 = 1 .

So each link moves by exactly one unit and the level moves by at most four, with the possible changes
exactly `{−4, −2, 0, 2, 4}`. **This is the finite range that (A2) asks for, with `k₀ = 4`.**

The fusion rule is certified *exactly*, as the identity `U₁·U_n = U_{n−1} + U_{n+1}` between the
characters — the Chebyshev polynomials of the second kind, which have integer coefficients — checked to
spin 24. The tensor-power multiplicities are then computed twice, once by iterating this fusion rule and
once by the ballot formula, and the two agree in **336** places.

## Lemma W2 — the number of quanta, not the number of plaquettes

On the spatial slice **every link lies in exactly four plaquettes**. A plaquette term acts as the identity
unless it touches an excited link, and an identity term contributes only the scalar that Review 104's
Lemma N2 removed. Therefore on a state with `m` excited links,

> **at most `4m` of the `N` terms do anything, whatever `N` is.**

**This is the whole difference between Review 105 and the triangle inequality**, and it is pure incidence
counting. Certified on periodic slices of side 2, 3, 4 and 5:

| side | links | plaquettes | most terms seen acting |
|---|---|---|---|
| 2 | 24 | 24 | 19 |
| 3 | 81 | 81 | 24 |
| 4 | 192 | 192 | 24 |
| 5 | 375 | 375 | 24 |

`N = 3L³` grows from 24 to 375 while the count of acting terms stays capped at `4m = 24` — and attains it,
so the bound is tight and not slack. The 192 of the earlier reviews is this table's third row.

## Lemma W3 — the band structure is the character expansion, and β is computed

For the single-plaquette weight `exp(b·χ_{1/2})` the character coefficients are

    c_n(b) = Σ_{k ≥ n, k ≡ n (mod 2)}  (b^k / k!) · (multiplicity of spin n/2 in the k-th tensor power) ,

and those multiplicities are the integers of Lemma W1. The series is summed with an **exact rational tail
bound**, so `c_n/c_0` is bounded by an exact rational. That is (B1), with `β = c₁/c₀` **computed rather
than assumed**:

| coarse coupling | `β` at most | band condition `σβ < 1`, `σ = 2` |
|---|---|---|
| 1/439 | 2278/10⁶ | holds |
| 1/10 | 99834/10⁶ | holds |
| 1/4 | 247436/10⁶ | holds |
| 1/2 | 480388/10⁶ | holds |
| 1 | 866255/10⁶ | fails |
| 3/2 | 1135848/10⁶ | fails |
| 2 | 1316095/10⁶ | fails |

The band condition holds for every coarse coupling up to **1/2**. Note the first row: the `β = 1/439` that
Reviews 105 and 106 used as the model's level suppression is exactly what a coarse coupling of 1/439
produces — `2278/10⁶` against `1/439 = 2278/10⁶`. The regime where the box number is small sits far inside
the band condition.

## What is not claimed

What remains an input is **the size of one term**, the `ε` of (A1) and (A2). That is now a
**one-plaquette** quantity — how far the blocked weight departs from the fitted model on a single
plaquette — and no longer a statement about the slice as a whole or about an abstract graded space.

(B1) is discharged here for the **single-plaquette model**, not for the blocked weight itself; the blocked
weight is that model plus the departure whose size is the same `ε`.

So the ledger across four reviews reads:

| review | what was left open | kind |
|---|---|---|
| 101–104 | `d ≤ Nε`, with `ε ≤ 0.0033` and worsening as `1/N` | a numerical bound on a global spectral quantity |
| 105 | a bound per excitation | weaker, still spectral |
| 106 | (B1), (A1), (A2) on an abstract graded space | structural, volume-free |
| **107** | **the size of one term on one plaquette** | **local, and a single number** |

**This review discharges rather than reduces** — the three structural hypotheses are now theorems about
SU(2), not assumptions. But it does **not** close the problem: one local number is still unproved.

**Every conclusion of Reviews 101 to 106 is unchanged.** `YM4-LANDING-R94` stays CONDITIONAL, the checked
homogeneous endpoint stays at `β ≤ 17/50`, and the continuum mass gap stays **OPEN**.

## The check

Integers only: no floating point, no division except exact floor division, no square roots, no solver.
The character coefficients are exact rationals with a certified truncation. `python3 -I -X utf8
chars107.py` and the same with `-O` produce byte-identical output, frozen as `chars107.hbp`. Seven
negative controls, all rejected: the fusion rule claimed to skip a neighbour; the level claimed to move by
at most two; a link claimed to lie in three plaquettes; the acting terms claimed strictly below `4m`; the
tensor powers claimed to give equal multiplicities; the truncation claimed exact with no tail; and the
band condition claimed at a coupling where it fails.
