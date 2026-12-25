# Review 106 — The per-excitation bound, proved

**Date.** 24 December 2026. **Class.** Proof of a hypothesis. **Status.** DRAFT_CHECKED.
**Review level.** Written by an AI and checked by the same AI. No second reviewer, no human review and no
external review are recorded.

## What this closes

Review 105 replaced the triangle inequality over the time slice by a sum over excitation levels and left
exactly one hypothesis open:

    a_i / a_1  ≤  α^{m(i)} (b_i / b_1)                                           (S3)

— a local perturbation moves an `m`-quantum state by a factor at most `α^m`. **This note proves (S3)**
from two structural properties of a local operator on a graded space, and nothing else. The engine is a
Schur complement, used twice.

## Theorem V0 — a Schur complement excludes eigenvalues quadratically

> **Theorem V0.** Let `A` be symmetric, split as `[[P, R],[Rᵀ, Q]]`. If `t ∈ spec(A)` and `t ∉ spec(Q)`,
> then `t ∈ spec(P + R(t − Q)^{-1}Rᵀ)`, so by Weyl
>
>     dist(t, spec P)  ≤  ‖R‖² / dist(t, spec Q) .

*Proof.* Write the eigenvector as `(x, y)`. The second block row gives `y = (t − Q)^{-1}Rᵀx`, and
substituting into the first gives `(P + R(t−Q)^{-1}Rᵀ)x = t x`. The perturbation has norm at most
`‖R‖²/dist(t, spec Q)`, and Weyl's inequality moves an eigenvalue by at most the norm of the
perturbation. ∎

The bound is **quadratic in the coupling**. That is the whole point: the first-order bound of Gershgorin
is useless here (Lemma V2). Certified as an exclusion — no eigenvalue of `A` lies where the two distances
forbid it — through an exact integer determinant, on **590** instances with no violation, **28** of them
within a factor four of the boundary. `P` and `Q` are taken diagonal, which costs nothing: the statement
is invariant under a block-diagonal orthogonal change of basis and `R` is arbitrary.

## Theorem V — every level-m eigenvalue stays in its own window

Grade the slice space `H = H₀ ⊕ H₁ ⊕ … ⊕ H_M`, with `H₀` the vacuum. Suppose

- **(B1)** the model's operator `B` is block diagonal with `spec(B_m) ⊆ [β^m/σ, β^m]`;
- **(A1)** the diagonal blocks of `A` are close to `B`'s: `‖A_mm − B_m‖ ≤ c·m·ε·β^m`;
- **(A2)** the off-diagonal blocks obey `‖A_{mm'}‖ ≤ c·max(m,m')·ε·β^{(m+m')/2}`.

**(A2) is locality in the level.** A local operator acts on the quanta that are there, so its matrix
elements grow with the **number of quanta**, not with the number of plaquettes. That is the whole
difference between this and the triangle inequality.

> **Theorem V.** Under (B1), (A1), (A2), apply Theorem V0 twice — once splitting the levels below `m`
> from the rest, once splitting level `m` from the levels above. Then every eigenvalue of `A` in the
> level-`m` band satisfies
>
>     |λ − spec(A_mm)|  ≤  ‖R₁‖²/d₁ + ‖R₂‖²/d₂ ,
>
> and both terms have relative size `O(ε²)` with **no factor of the volume and no factor of `1/β`**. So
> every level-`m` eigenvalue stays in a window of relative half-width `c·m·ε + O(ε²)`, which is (S3).

Why two splits and not one. The largest off-diagonal block at level `m` is the one to level `m−1`, of
size `β^{m−1/2}cmε`; the *nearest* other band is level `m+1`, at distance `β^m(1−β)`. Pairing the large
coupling with the small gap costs a factor `1/β`. The two natural splits pair each coupling with its own
gap: the low part gets `β^{2m−1}/β^{m−1} = β^m`, the high part `β^{2m+1}/β^m = β^{m+1}`. Both are clean.

Certified on **120** graded integer instances with no violation, at four levels. The eigenvalues are
counted by **the signs of the leading principal minors** — Jacobi's theorem — so no eigenvalue is ever
computed. The minors themselves are produced by the fraction-free elimination of Bareiss and checked
against determinants computed by expansion over permutations on **378** small matrices, so the counting
machinery is certified and not assumed.

The instances use bands far **tighter** than (B1) allows, of relative width `c·m·ε`, so that the windows
are not satisfied for free: a control checks that the bare bands, with no allowance for the perturbation,
do **not** hold.

## Lemma V1 — the volume's only residual role

The total number of plaquettes survives in exactly one condition: **the extensive distortion must not
close the level gaps**,

    σ β (1 + c M ε)  <  1 − c m ε .

Because `β` is small, this is weak. At the instance parameters (`β = 1/16`, `σ = 2`) it tolerates
`cMε ≤ 6975999/10⁶ ≈ 6.98`. At the model's own parameters (`β = 1/439`, `σ = 2`) it tolerates
`cMε ≤ 217841499/10⁶ ≈ 217.8`.

| route | what it demands of the extensive distortion `Nε` | per plaquette, `N = 192` |
|---|---|---|
| the triangle inequality (Reviews 101–104) | `≤ 64/100` | `≤ 64/19200 ≈ 0.0033` |
| Lemma V1 | `≤ 217841499/10⁶ ≈ 217.8` | `≤ 217841499/192000000 ≈ 1.13` |

a factor of about **340**. The volume is no longer what binds. What binds instead is `c·m·ε ≲ α − 1`,
which carries the **level** `m` and not `N`, and `α` comes from Review 105's budget.

## Lemma V2 — one split is not enough

Using Theorem V0 once, with the single nearest gap, against using it twice with the two natural splits:
the one-split bound is worse by up to **46/4 = 11.5** at `β = 1/16`, consistent with the predicted `1/β =
16`, and it is worse in **113** of the cases examined. The quadratic bound is also what makes the
argument possible at all: a control exhibits data where the first-order reading
`dist(t, spec P) ≤ ‖R‖` is false.

## What is not claimed

**(B1), (A1) and (A2) are now the input, and they are not proved here for the blocked SU(2) transfer
operator.** They are structural statements about a local operator on a graded space, and they are
strictly weaker than (S3), which was strictly weaker than the triangle inequality it replaced. The chain
of what has been asked for is

    (Reviews 101–104)  d ≤ N ε, a bound on a spectral quantity, volume-sized
      →  (Review 105)  (S3), a bound per excitation
        →  (Review 106)  (A1) and (A2), locality in the level

Each step is strictly weaker than the one before. **None of them is discharged for the actual blocked
weight.** The frontier has moved from a bound on a spectral quantity to a structural property of a local
operator; it has not been closed, and this note does not claim otherwise.

**Every conclusion of Reviews 101 to 105 is unchanged.** `YM4-LANDING-R94` stays CONDITIONAL, the checked
homogeneous endpoint stays at `β ≤ 17/50`, and the continuum mass gap stays **OPEN**.

## The check

Integers only: no floating point, no division except exact floor division and the exact division of the
Bareiss elimination, no square roots, no eigenvalue solver. `python3 -I -X utf8 levels106.py` and the
same with `-O` produce byte-identical output, frozen as `levels106.hbp`. Eight negative controls, all
rejected:

1. the exclusion of Theorem V0 claimed where the two distances do not forbid an eigenvalue;
2. the first-order reading `dist(t, spec P) ≤ ‖R‖`, which the Schur bound does not give;
3. an off-diagonal block pushed far above its cap — locality in the level dropped;
4. a level pushed up into the band above it — the gaps closed;
5. a count demanded from a matrix with a vanishing leading pivot;
6. the count above a point below the whole spectrum claimed wrong;
7. the one-split and two-split bounds claimed to agree;
8. the model's bare bands claimed to hold with no allowance for the perturbation.
