# Review 102: replication targets and expected output (frozen before import)

Date: 2026-12-24.

**Status: Post-exploration replication, not a prospective prediction.**

This file and `review102/tight102.hbp` are committed before the Review 102 program, test, workflow or note is in this repository. CI checks that order.

## Subject and class

**MULTIPLICATIVE BOUND.** Theorem J: if `(1 − d) B ⪯ A ⪯ (1 + d) B` with `r = (1 + d)/(1 − d)`, then `exp(e_A) ≤ (1 + r²(exp(e_B) − 1))²`. The error of a fitted model is therefore **proportional to the box number**, not added to it, and the admissible relative distance **grows** as the model's box number falls — the opposite of the additive bound of Review 101. No status changes, and the checked homogeneous endpoint stays at **β ≤ 17/50**.

**Theorem J does not supersede Theorem H.** Both are proved and both are checked on every instance; which is tighter depends on the regime, and the program counts it.

## Bytes to be imported

| File | SHA-256 |
|---|---|
| `review102/tight102.py` | `395084d0b5a5898a1146e1ff3a2cecadc809c334cd46c1bacb1a3076b0a7100c` |

## Frozen expected output

| Output | SHA-256 |
|---|---|
| `review102/tight102.hbp` | `dc893df8b11cacbb339a94e712f2cc054e1b3bc7696bef95afb273ec33e922bb` |

## Targets

**P1 (Theorem J).** 851 certified instances over sizes 2 to 6 and two families, the smallest admissible `d` found first on an exact rational grid. No violation. No eigenvalues computed.

**P2 (Lemma J0).** The trace sequence is log-convex — `Tr B²·Tr B⁶ ≥ (Tr B⁴)²` and `Tr B⁴·Tr B⁸ ≥ (Tr B⁶)²` — so `S₄ ≤ S₂` and `S₂ ≤ exp(e) − 1`: 851 instances.

**P3 (the comparison, read honestly).** Both bounds hold in all 851. Theorem J is the tighter in **108 of 402** generic instances, in **246 of 449** gapped ones, and in **313 of 377** instances whose box number is genuinely small (`exp(e_B) − 1 ≤ 1/4`, checked exactly). **Theorem J is not always better**; where the distance is itself tiny, Theorem H wins.

**P4 (Corollary J1).** The admissible relative distance grows as the model's box number falls. For the threshold `1/25` and a model box number of `0.002`: Theorem H allows `d ≤ 0.0050`, Theorem J allows `d ≤ 0.52`.

**N1 (negative controls).** Six refusals: a distance outside the range; an operator whose fourth trace vanishes; the claim that Theorem J fails somewhere; Theorem J asserted with the two matrices swapped; the claim that the trace sequence is not log-convex; and an indefinite matrix offered to the decomposition.

## Scope

- Theorem J needs a **time-local transfer representation** and **positivity** of the transfer operator, both hypotheses of Review 94 that are not established for the real blocking.
- What remains open is a bound on the operator norm, on one time slice, of the part of the blocked action the fit does not explain. The note records that the requirement moves from `2.6 × 10⁻⁵` to about `2.2 × 10⁻³` per plaquette and **does not claim it is attained**.
- **Review:** written by an AI and checked by the same AI. No second reviewer, no human review, no external review.
- **The continuum mass gap is OPEN.**
