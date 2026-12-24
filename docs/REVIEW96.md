# Review 96: the matrix laws around the lemmas

Date: 2026-12-24. Program in [`review96/`](../review96/). Expected output frozen at `3b35edf` before the import ([targets](REVIEW96-REPLAY-TARGETS.md)). Read [Review 95](REVIEW95.md) first.

| Part | Evidence | Status |
|---|---|---|
| Three laws certified per instance by integer positivity tests | `matrix96.py`, integers only, no solver | MEASURED_PASS |
| Three laws confirmed on instances only, their proofs in the notes | `matrix96.py` | MEASURED on instances; **not a proof** |
| An independent integer-only audit of the ten programs of this chain | the auditor of The matrix law essentials | MEASURED_PASS, 0 violations in 10 files |

**Class: MATRIX LAWS. No status changes. The checked homogeneous endpoint stays at β ≤ 17/50 (Review 72), and the continuum mass gap is OPEN.**

## 1. What this is

Review 95 certified the **polynomial cores** of the lemmas. Around those cores sit steps about matrices and operators: Bessel's inequality, Cauchy–Schwarz for traces, the behaviour of power sums, and the convexity step in Theorem B of Review 89. This note takes those steps one at a time and checks them with exact integer matrices.

The method and the integer-only rule come from [The matrix law essentials](https://github.com/JesseBrown1980/The-matrix-law-essentials): integer certificates with no floating point, no division and no solver. Positive definiteness is decided by Sylvester's criterion with fraction-free (Bareiss) determinants, so every intermediate value is a whole number.

## 2. Two kinds of evidence, kept apart

| | Meaning |
|---|---|
| **CERTIFIED** | the statement follows from an identity or a positivity test that integer arithmetic settles here, for each instance shown |
| **CHECKED** | the general law is proved in the notes; only instances of it are confirmed here |

**Instances are not a proof of a general law.** Three of the six below are only checked, and the note says so in its receipt as well.

## 3. The laws

| Law | Where it is used | Evidence | Instances |
|---|---|---|---|
| **M1.** Every Gram matrix is positive semidefinite | Review 93, Lemma E; Review 88, the matrix elements ⟨s\|F\|t⟩ | CERTIFIED per instance, by Sylvester | 240 |
| **M1b.** Σᵢ⟨w,vᵢ⟩²·∏_{j≠i}⟨vⱼ,vⱼ⟩ ≤ ⟨w,w⟩·∏ⱼ⟨vⱼ,vⱼ⟩ for orthogonal vᵢ — Bessel with the denominators cleared | Review 93, Lemma E | CERTIFIED per instance | 180 |
| **M2.** Tr(XY)² ≤ Tr(X²)·Tr(Y²) for symmetric X, Y | Review 89, Theorem B, the term with both indices excited | CERTIFIED per instance, as a 2×2 Gram determinant | 240 |
| **M3.** Tr(T^{sq}) ≤ (Tr T^s)^q for T positive semidefinite | Review 82, Lemma 2 — the step where p-norms decrease | CHECKED | 1440 |
| **M4.** (Σx^{2q})·(Σx)^{2q−2} ≥ (Σx²)^{2q−1} for x ≥ 0 | Review 82, Lemma 2 — the Hölder step | CHECKED | 714 |
| **M5.** Tr(C T^p C T^p) ≤ Tr(C T^g C T^{2p−g}) for T ⪰ 0, C symmetric, 0 ≤ g ≤ 2p | Review 89, Theorem B — moving the separation to a whole number of steps | CHECKED; its core certified | 1350 |

**The core of M5.** In the eigenbasis of T the difference is Σ_{ab} C_{ab}²·(μ_a^{g/2}μ_b^{p−g/2} − μ_a^{p−g/2}μ_b^{g/2})², so the whole law rests on 2uv ≤ u² + v², that is (u−v)² ≥ 0. That identity is **certified** over the integers (500 instances), and it is also the pairing step of Lemma E of Review 93.

## 4. An independent audit of the earlier programs

The same repository supplies an integer-only auditor (`python/audit/integer_only_audit.py`) written for a different project, with its own rules: it rejects float literals, true division, `float()`, `Decimal`, `Fraction`, float format specifiers and wall-clock timing.

Run on the ten programs of this chain — `certify95.py`, `land94.py`, `reach93.py`, `recon93.py`, `reach91.py`, `half82.py`, `recon82.py`, `reach85.py`, `reach88.py`, `reach90.py` — it reports **0 violations in all ten**.

That is a check of the arithmetic discipline by a tool nobody wrote for this purpose. It says nothing about whether the mathematics is right.

## 5. Controls

Six deliberate errors, all rejected: an indefinite matrix passed to the positivity test; a semidefinite matrix that is not definite; a Gram entry perturbed so that Cauchy–Schwarz should fail; the power-sum inequality reversed; and the arithmetic–geometric mean step reversed. The identity Gram is accepted, as it must be.

Normal and `-O` output are identical.

## 6. What this does not cover

- **M3, M4 and M5 are checked on instances, not proved here.** Their proofs are in the notes of Reviews 82 and 89, read by one AI.
- Theorem B of Review 89 as a whole, and the estimates of Reviews 85, 88, 90, 91 and 93, are not covered. Those are inequalities about specific operators, not general laws.
- Theorem D of Review 94 is not covered.
- No second reviewer, no human review, no external review of this note.
- The checked homogeneous endpoint stays at β ≤ 17/50. The hypothesis H(ℓ) and the continuum mass gap remain **OPEN**.
