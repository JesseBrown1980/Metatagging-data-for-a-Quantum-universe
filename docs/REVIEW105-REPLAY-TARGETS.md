# Review 105: replication targets and expected output (frozen before import)

Date: 2026-12-24.

**Status: Post-exploration replication, not a prospective prediction.**

This file and `review105/cluster105.hbp` are committed before the Review 105 program, test, workflow or note is in this repository. CI checks that order.

## Subject and class

**REPLACEMENT OF AN ESTIMATE.** Reviews 101 to 104 reduce the box-number error to a two-sided comparison of spectra, and everything after that is proved. The one large factor left was not in any of those theorems but in the single estimate used to *supply* the distance: the unexplained part of the blocked action is a sum of one local term per plaquette of the slice, and the distance was bounded by the **triangle inequality**, `d ≤ N ε` with `N = 192`. That demands `ε ≤ 333/100000` per plaquette and falls off as `1/N`, so it can never survive a continuum limit. This review replaces it. **No conclusion of Reviews 101 to 104 changes**, no status changes, and the checked homogeneous endpoint stays at **β ≤ 17/50**.

## Bytes to be imported

| File | SHA-256 |
|---|---|
| `review105/cluster105.py` | `6ee768074ef85473f9a2d828e74e5f2f21bfc4c40a07e64f1ce936517c3bd934` |

## Frozen expected output

| Output | SHA-256 |
|---|---|
| `review105/cluster105.hbp` | `12c5a6b7f8734b8dd4a534eee40916443ece94164983e93accf1f404624c986d` |

## Targets

**P1 (Lemma R0).** The triangle inequality is **tight** for the spread: `N` commuting local terms, each of spread exactly one unit, whose sum has spread exactly `N` units. Certified at `N = 1, 2, 3, 8, 24, 192`. So the volume factor is a real feature of the spread and not slack — any gain must come from not asking for the spread over the whole slice.

**P2 (Theorem R).** The comparison is only needed on the **low-lying** spectrum: if it holds for `i ≤ k` and merely `a_i ≤ Λ b_i` beyond, then `S_T(A) ≤ r^T S_T^{≤k}(B) + μ^T S_T^{>k}(B)` with `μ = Λ/(1−d)`. **462** instances, no violation; in **270** of them the comparison of Review 104 fails somewhere on the tail, so the theorem applies where that hypothesis does not hold at all. The volume factor now multiplies only the model's spectral tail.

**P3 (Theorem S).** The sum over plaquettes is replaced by a sum over **excitation levels**: under level suppression, level counting and a bounded distortion **per excitation**, `S_T(A) ≤ C Σ_m (N^m/m!) (αβ)^{Tm}`. **867** instances, no violation; in **243** some eigenvalue is distorted by more than two excitations' worth, so a single uniform cap would not have covered them. **There is no cap on the total distortion across the slice at all.**

**P4 (Corollary S1, the budget).** Frozen inputs: threshold `1/25`, model box number `1/500`, `N = 192`, `T = 2`, `β = 1/439`, `C = 1`, four levels, head share `15/16`. Found by bisection on a grid of `10⁻⁶`: largest admissible `exp(e_A) − 1 = 19803/10⁶`; old-route cap on every eigenvalue `3146664/10⁶`; old-route cap per plaquette `1 + 5988/10⁶`; Theorem R head cap `3046745/10⁶` with tail caps `1738720/10⁶`, `17387200/10⁶`, `173872003/10⁶`, `1738720038/10⁶` at tails `10⁻⁴` to `10⁻¹⁰`; Theorem S cap per excitation `4436565/10⁶` with **no cap on the total**.

**N1 (negative controls).** Eight refusals inside the program: the head hypothesis dropped; the tail hypothesis dropped; the level suppression dropped; the level counting dropped; the per-excitation hypothesis dropped; the triangle inequality claimed strict; the budget taken one grid step past its boundary; and the per-excitation cap applied per plaquette under the old route. The test adds ten changes to the program, each of which must break it.

## Mutations that do not discriminate, recorded rather than counted

Three candidate changes were run and left out of the test because the program still passes with them:

- exchanging `(q+p)` for `(q−p)` in the head term of Theorem R's bound — in the generated range the tail term dominates;
- replacing `N^m` by `N` in the level bound — the generated multiplicities are small enough that the bound still holds;
- relaxing `β < 1` to `β ≤ 1` in the guard — the generator never produces `β = 1`.

## Scope

- **The level-wise hypothesis of Theorem S is the new open input and is NOT proved here.** It is what a convergent cluster expansion for the blocked weight would supply. It is strictly weaker than the triangle inequality it replaces, which is the point. Review 105 replaces one open problem by a weaker open problem; it does not close it.
- The level suppression and level counting are properties of the **model's** spectrum, stated as hypotheses and verified only on instances.
- The ratio `3436565/5988` quoted in the receipt compares two allowances in **different units** — one per excitation, one per plaquette — and is labelled as such. The unit-free statement is that Theorem S places **no cap on the total**.
- The instances use diagonal matrices, where the theorems are spectral and the eigenvalues are exact integers, so nothing is lost.
- **Review:** written by an AI and checked by the same AI. No second reviewer, no human review, no external review.
- **The continuum mass gap is OPEN.**
