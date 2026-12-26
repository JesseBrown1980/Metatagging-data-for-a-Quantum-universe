# Review 119 — Review 106's chaining, closed

**Date.** 26 December 2026. **Class.** Repair that closes a hole. **Status.** DRAFT_CHECKED.
**Review level.** Written by an AI and checked by the same AI, prompted by a different AI reading the work
cold. No human review and no external review are recorded.

## Why this exists

Review 106 reaches its window by applying Theorem V0 twice. The second application's lower bound is valid
only if the eigenvalue already lies in the unperturbed level-`m` window — which is what that application
is meant to establish. **The hypothesis was assumed, not derived.** The program checked the final window
by exact eigenvalue counting, which is a different and weaker kind of evidence for the *proof*.

## What it closes

**The chaining.** The shift is the least fixed point of `F(d) = sum_i r_i/(d_i - d)`, and `F` is increasing
below the smallest gap, so a fixed point exists below any integer `w` with `F(w) <= w`. This review
exhibits the least such `w` for **all 120 chainings** — 30 instances, four levels each — as one exact
integer inequality. Largest witness **7**, smallest level gap **14863**.

**And it survives the couplings Review 106 ignored.** `row_cap` is a row sum of the diagonal block only,
so the blocks between two levels on the same side of `m` are not covered. The largest such push is
**3632**, up to a **quarter** of its own gap. With every gap reduced by its push, the bootstrap still
closes — largest witness **8**. No conclusion of Review 106 moves.

## What it corrects

**The quadratic term is not load-bearing in the certificate.** Forcing it to zero certifies the same 120
instances with no violations. The algebra of the note is right; the certificate tests the window, not the
order of the term producing it.

**The receipt asserted a step the program never performs.** `hypothesis_S3_of_review_105=PROVED_FROM_
LOCALITY_IN_THE_LEVEL` is withdrawn — nothing in `levels106.py` computes `alpha`. The step does go
through, and it is supplied here: `(1 + x + y)^m >= 1 + m x + y` for `m >= 1`, certified over a grid,
160 cases. **Level one is the binding case and is an equality** — `alpha` must absorb the quadratic.

**Two controls fired for reasons unrelated to their claims.** Both chose a `t` that is not an eigenvalue of
`A`. They are replaced by one matrix that witnesses both points at once: `A = [[3, 2], [2, 0]]`, with
eigenvalues exactly 4 and −1. At `t = −1` the first-order reading is **false at a genuine eigenvalue**, and
the quadratic reading holds with **equality** — so the strict inequality in V0 cannot be weakened to `>=`.

## What this does not claim

The chaining is closed **for the instances Review 106 runs, at its own constants**. The witness is
exhibited, not derived in closed form; this is not a proof of the chaining for an arbitrary graded
operator.

## Replication

`review119/chain119.py`, expected output `review119/chain119.hbp`, targets frozen in
[`REVIEW119-REPLAY-TARGETS.md`](REVIEW119-REPLAY-TARGETS.md) before the program was imported. The helpers
inherited from Review 106 are copied unchanged so the instances, seed and bands are identical. Integers
only. Eight negative controls, all rejected; six source mutations replayed by the test, all caught.
