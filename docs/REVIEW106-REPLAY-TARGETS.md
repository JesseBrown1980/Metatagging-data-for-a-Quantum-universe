# Review 106: replication targets and expected output (frozen before import)

Date: 2026-12-24.

**Status: Post-exploration replication, not a prospective prediction.**

This file and `review106/levels106.hbp` are committed before the Review 106 program, test, workflow or note is in this repository. CI checks that order.

## Subject and class

**PROOF OF A HYPOTHESIS.** Review 105 replaced the triangle inequality over the time slice by a sum over excitation levels and left one hypothesis open: that a local perturbation moves an `m`-quantum state by a factor at most `α^m`. This review **proves** it from two structural properties of a local operator on a graded space — locality in the level — using a Schur complement twice. **No conclusion of Reviews 101 to 105 changes**, no status changes, and the checked homogeneous endpoint stays at **β ≤ 17/50**.

## Bytes to be imported

| File | SHA-256 |
|---|---|
| `review106/levels106.py` | `da653d0304eac4498600f2fe3fa80723e318b75f7ac8cd5bd31d683154b8dc84` |

## Frozen expected output

| Output | SHA-256 |
|---|---|
| `review106/levels106.hbp` | `a94cd83dcde9528c533fcdbb95a5d6405f958399b7e623b743eea942868819fe` |

## Targets

**P1 (Theorem V0).** A Schur complement excludes eigenvalues **quadratically** in the coupling: if `t` is an eigenvalue of `A = [[P,R],[Rᵀ,Q]]` and not of `Q`, then `dist(t, spec P) ≤ ‖R‖²/dist(t, spec Q)`. Certified as an exclusion through an exact integer determinant: **590** instances, no violation, **28** within a factor four of the boundary. The counting machinery itself is certified: the leading principal minors produced by the fraction-free elimination of Bareiss are checked against determinants computed by expansion over permutations on **378** small matrices.

**P2 (Theorem V).** Under the band hypothesis (B1) and locality in the level (A1), (A2), applying Theorem V0 **twice** — once splitting the levels below `m`, once splitting level `m` from the levels above — puts every level-`m` eigenvalue in a window of relative half-width `c m ε + O(ε²)`, with **no volume factor and no factor of 1/β**. That is hypothesis (S3) of Review 105. **120** graded instances, no violation, four levels, eigenvalues counted by the signs of the leading principal minors so that none is ever computed.

**P3 (Lemma V1).** The only condition in which the total number of plaquettes survives is that the extensive distortion must not close the level gaps, `σβ(1 + cMε) < 1 − cmε`. At the instance parameters (`β = 1/16`, `σ = 2`) this tolerates `cMε ≤ 6975999/10⁶`; at the model's own (`β = 1/439`) it tolerates `cMε ≤ 217841499/10⁶ ≈ 217.8`, against the old route's `Nε ≤ 64/100` — a factor of about **340**, or `≈ 1.13` per plaquette against `≈ 0.0033`.

**P4 (Lemma V2).** One split, with the single nearest gap, costs a factor `1/β`; two splits do not. The one-split bound is worse by up to **46/4** at `β = 1/16`, consistent with `1/β = 16`, and worse in **113** of the cases examined.

**N1 (negative controls).** Eight refusals inside the program: the exclusion claimed where the distances do not forbid an eigenvalue; the first-order reading `dist(t, spec P) ≤ ‖R‖`; an off-diagonal block above its cap; a level pushed into the band above it; a count demanded from a vanishing leading pivot; the count above a point below the spectrum claimed wrong; the one-split and two-split bounds claimed equal; and the model's bare bands claimed to hold with no allowance. The test adds ten changes to the program, each of which must break it.

## Mutations that do not discriminate, recorded rather than counted

Two candidate changes were run and left out of the test because the program still passes with them:

- replacing `frob*v*v` by `frob*v//v` in the gap condition of Theorem V0 — most instances are generated with a small denominator, where the two agree;
- the earlier draft's Bareiss sign flip, which did **not** discriminate until the minor self-check against permutation expansion was added. It now does, and is counted; this is recorded because it shows the self-check was necessary rather than decorative.

## Scope

- **(B1), (A1) and (A2) are now the input and are NOT proved here for the blocked SU(2) transfer operator.** They are structural statements about a local operator on a graded space, strictly weaker than (S3), which was strictly weaker than the triangle inequality it replaced. The chain of demands is `d ≤ Nε` → (S3) → (A1),(A2), each strictly weaker, **none discharged for the actual blocked weight**. The frontier has moved; it has not been closed.
- The instances use bands far **tighter** than (B1) allows, so that the windows are not satisfied for free; a control checks that the bare bands do not hold.
- `P` and `Q` are taken diagonal in Theorem V0, which costs nothing: the statement is invariant under a block-diagonal orthogonal change of basis and `R` is arbitrary.
- **Review:** written by an AI and checked by the same AI. No second reviewer, no human review, no external review.
- **The continuum mass gap is OPEN.**
