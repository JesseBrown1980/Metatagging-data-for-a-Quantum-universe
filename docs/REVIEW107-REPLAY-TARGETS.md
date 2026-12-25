# Review 107: replication targets and expected output (frozen before import)

Date: 2026-12-24.

**Status: Post-exploration replication, not a prospective prediction.**

This file and `review107/chars107.hbp` are committed before the Review 107 program, test, workflow or note is in this repository. CI checks that order.

## Subject and class

**DISCHARGE OF STRUCTURAL HYPOTHESES.** Review 106 proved the per-excitation bound from three hypotheses about an abstract graded space. This review supplies the grading — the **character grading of SU(2)** — and discharges the structural part of all three. What remains is the size of one term on one plaquette. **No conclusion of Reviews 101 to 106 changes**, no status changes, and the checked homogeneous endpoint stays at **β ≤ 17/50**.

## Bytes to be imported

| File | SHA-256 |
|---|---|
| `review107/chars107.py` | `c3796c3abc6557609f2d57edfcbff9a6d1b7df9be8872f81ca6c85678803c883` |

## Frozen expected output

| Output | SHA-256 |
|---|---|
| `review107/chars107.hbp` | `6826fbc2161b4850f3ad6f731e9c10fb7ee606842b486948dd854ab4dc6808b3` |

## Targets

**P1 (Lemma W1).** A plaquette multiplies each of its four links by the fundamental, and `n ⊗ 1 = (n−1) ⊕ (n+1)`, so the level moves by at most four, with changes exactly `{−4,−2,0,2,4}` — the finite range (A2) asks for, `k₀ = 4`. The fusion rule is certified exactly as `U₁·U_n = U_{n−1} + U_{n+1}` between Chebyshev polynomials of the second kind, checked to spin 24, and the tensor-power multiplicities agree with the ballot formula in **336** places.

**P2 (Lemma W2).** Every link lies in **exactly four** plaquettes, so at most `4m` of the `N` terms act on a state with `m` excited links, whatever `N` is. Certified on periodic slices of side 2, 3, 4, 5, where links and plaquettes both run 24, 81, 192, 375 while the acting count stays capped at `4m = 24` **and attains it**.

**P3 (Lemma W3).** The band structure is the character expansion of `exp(b χ_{1/2})`, summed with an exact rational tail bound, so `β = c₁/c₀` is **computed, not assumed**: `2278/10⁶` at coupling 1/439, `99834/10⁶` at 1/10, `247436/10⁶` at 1/4, `480388/10⁶` at 1/2, then `866255/10⁶`, `1135848/10⁶`, `1316095/10⁶`. The band condition `σβ < 1` with `σ = 2` holds up to coupling **1/2**. The `β = 1/439` used by Reviews 105 and 106 is exactly what coupling 1/439 produces.

**N1 (negative controls).** Seven refusals inside the program: the fusion rule claimed to skip a neighbour; the level claimed to move by at most two; a link claimed to lie in three plaquettes; the acting terms claimed strictly below `4m`; the tensor powers claimed to give equal multiplicities; the truncation claimed exact with no tail; and the band condition claimed at a coupling where it fails. The test adds eleven changes to the program, each of which must break it.

## Mutations that do not discriminate, recorded rather than counted

One candidate change was run and left out of the test because the program still passes with it: replacing the tail bound by zero. At these couplings the tail is numerically negligible, so no band verdict changes — the control `TAIL_DROPPED` still catches the claim that the tail is exactly zero, which is what matters.

## Scope

- **What remains an input is the size of one term**, the `ε` of (A1) and (A2). It is now a **one-plaquette** quantity, not a statement about the slice or an abstract graded space.
- **(B1) is discharged for the single-plaquette model, not for the blocked weight itself.** The blocked weight is that model plus the departure whose size is the same `ε`.
- This review **discharges rather than reduces** — the three structural hypotheses become theorems about SU(2) — but it does **not** close the problem: one local number is still unproved.
- **Review:** written by an AI and checked by the same AI. No second reviewer, no human review, no external review.
- **The continuum mass gap is OPEN.**
