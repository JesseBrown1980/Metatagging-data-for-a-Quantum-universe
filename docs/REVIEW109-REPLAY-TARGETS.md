# Review 109: replication targets and expected output (frozen before import)

Date: 2026-12-24.

**Status: Post-exploration replication, not a prospective prediction.**

This file and `review109/four109.hbp` are committed before the Review 109 program, test, workflow or note is in this repository. CI checks that order.

## Subject and class

**THE FOUR-DIMENSIONAL COMPUTATION.** Review 108 computed the one-plaquette departure for decimation along one direction and said plainly that the four-dimensional blocking was not computed. This review does the four-dimensional geometry and convergence, and computes the departure there. **No conclusion of Reviews 101 to 108 changes**, no status changes, and the checked homogeneous endpoint stays at **β ≤ 17/50**.

## Bytes to be imported

| File | SHA-256 |
|---|---|
| `review109/four109.py` | `13fdd6b700361c5c48ca0c8273b951b443b63ba09b87ced483557f5768c3a2f2` |

## Frozen expected output

| Output | SHA-256 |
|---|---|
| `review109/four109.hbp` | `f25ad04cd80f6cf28348589b9aee9837a264ea1e6679e2728f92a43f2e04b3f1` |

## Targets

**P1 (Lemma Y1).** The four-dimensional geometry by exact enumeration on a side-6 torus: 7776 plaquettes, 5184 links, four links to a plaquette, **six plaquettes to a link**, **twenty neighbours** through a shared link, and a minimal patch of **four plaquettes, twelve links, four internal links**.

**P2 (Lemma Y2).** Connected plaquette animals of area 1, 2, 3, 4 containing a fixed plaquette: **1, 20, 458, 11132**, each below the Fuss–Catalan bound **1, 20, 590, 20540** with degree 20.

**P3 (Theorem Y3).** `F(A+1)/F(A)` is bounded by `20²⁰/19¹⁹`, rounding up to **54**, so the tail is geometric. At the model suppression `1/439` the polymer sum is at most `2390/10⁶`; the largest suppression that stays below one half is `18425/10⁶`, a margin of **8**. The program also certifies `ρ₁(b) ≤ b` at every coupling used, so taking the coupling in place of the suppression is conservative.

**P4 (Theorem Y4).** The minimal surface gives `ρ_n⁴/(n+1)⁴`, reducing to Review 108's `ρ_n²/(n+1)` when the surface is one internal link wide; non-minimal surfaces are bounded by the polymer sum. Departures at most, over `10³⁰`: `255152758020094`, `8340331481993424`, `16082311630685963`, `873631630913372389`, `32589132086343425820` at fine couplings 1/1000, 1/500, 1/439, 1/200, 1/100. The requirement `3436565/16000000` is **met at every one**, with headroom between **6590703671** and **841791067306768**, asserted and not printed.

**N1 (negative controls).** Seven refusals inside the program: the degree claimed lower; the patch claimed to have no internal links; the bound claimed below the enumeration; the series claimed convergent outside its radius; the departure claimed small with the model left at the fine coupling; the remainder claimed zero; the character truncation claimed exact. The test adds twelve changes to the program, each of which must break it.

## Sensitivity, recorded

Three candidate mutations — dropping the geometric factor in the polymer tail, widening the blocked interval the wrong way, and using the wrong power of the dimension — **did not discriminate at first**, because the headroom in P4 is between `6.6×10⁹` and `8.4×10¹⁴` and no small change to the bound flips a verdict. Two frozen structural assertions were added for exactly this reason: the minimal-surface weight at unit suppression must be `1/16` for `n = 1` and `1/81` for `n = 2`, widening correctly under a remainder, and the polymer sum at a reference coupling must equal a frozen exact value. All three mutations now break the program and are counted.

## Scope

- **The convergence criterion is sufficient and crude.** The Fuss–Catalan count with degree 20 certifies only couplings below about `1/54`; the true strong-coupling radius is larger. This covers the **strong-coupling regime** — where the blocked theory lives once its box number is small, the regime Reviews 105 and 106 assume — and **not** `β ≈ 2.3`.
- **The polymer machinery is used, not reproved**: that the expansion *is* a convergent sum over connected surfaces once the criterion holds is the standard Kotecký–Preiss argument of Review 105. What is new is that its criterion is checked for the four-dimensional geometry at the model's own coupling.
- **This does not reach the continuum.** The chain still has to get from the bare coupling into this regime.
- **Review:** written by an AI and checked by the same AI. No second reviewer, no human review, no external review.
- **The continuum mass gap is OPEN.**
