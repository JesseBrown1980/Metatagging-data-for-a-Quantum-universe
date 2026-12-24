# Review 95: certificates for the core inequalities

Date: 2026-12-24. Program in [`review95/`](../review95/). Expected output frozen at `4e3ff09` before the import ([targets](REVIEW95-REPLAY-TARGETS.md)). Read [Review 82](REVIEW82.md) and [Review 89](REVIEW89.md) first.

| Part | Evidence | Status |
|---|---|---|
| Five polynomial statements, certified by integer arithmetic | `certify95.py`, integers only, no solver | MEASURED_PASS |
| The reduction of each lemma to its polynomial core | the notes of Reviews 82 and 89 | WRITTEN PROOF by one AI; no second reviewer |
| Agreement from a decision procedure for real closed fields | outside this repository | MEASURED, not part of the certificate |

**Class: CERTIFICATES. No status changes. The checked homogeneous endpoint stays at β ≤ 17/50 (Review 72), and the continuum mass gap is OPEN.**

## 1. What this is

The chain of proof candidates (Reviews 82 to 93) and the conditional bridge (Review 89) rest on a few inequalities. Each of their proofs, once the analysis is done, comes down to a statement about polynomials. **This note isolates those statements and certifies them with integer arithmetic alone**, so that they no longer depend on reading the algebra by eye.

It is **not** a formal proof of the lemmas. The reduction from each lemma to its polynomial core is still a written argument, read by one AI only.

## 2. What is certified

| Statement | Where it is used | Certificate |
|---|---|---|
| (1+b)²(1+a²) − (1+a)²(1+b²) = 2(b−a)(1−ab) | Review 82, **Lemma 1** (purity): it makes G(x) = (1+x)²/(1+x²) increasing on [0,1], which is the whole content of the lemma | polynomial identity over ℤ, 4 monomials |
| q·16^{q−1} ≥ 1 + 377(q−1)/100 for 1 ≤ q ≤ 2 | Review 82, **Lemma 2** (transverse step) | Bernstein coefficients on [0,1]; smallest 5·10⁵ against a scale of 2·10⁸ |
| 2ϱ²(1+my²) − 2my²(1+ϱ²) = 2(ϱ² − my²), and that this is ≥ 0 | Review 82, **Lemma 3** (time step) | identity over ℤ, then an expansion with no negative coefficient |
| H(r) ≤ 29/25 for 0 < r ≤ 3/100 | Review 89, **Lemma 4**, which fixes the constant τ = 29/25 in Theorem A | Bernstein coefficients on [0,1]²; smallest 1.45·10⁹ against a scale of 6·10¹⁰ |
| Σ_{k≥s} 1/k² ≤ 1/(s − ½) | Review 89, **Theorem A**, where the loss is summed over all rounds | identity over ℤ for the telescoping step |

**Why Bernstein coefficients.** Write a polynomial as Σ c_k·∏ xᵢ^{kᵢ}(1−xᵢ)^{dᵢ−kᵢ}. Every basis function in that sum is ≥ 0 on the box [0,1]ⁿ, so if every c_k ≥ 0 then the polynomial is ≥ 0 there. The c_k are integers when the coefficients are, and the program computes them exactly. The converse is false, so this can confirm but never refute: a negative coefficient means the certificate failed, not that the statement is false.

**How tight they are.** Lemma 2 has 0.25 % of its scale to spare and Lemma 4 has 2.4 %. These are not comfortable margins, which is why they are worth certifying rather than checking by eye.

## 3. The three inputs that are not certified

Each is standard, and each is stated as a hypothesis rather than proved here:

1. log(1+r) ≤ r − r²/2 + r³/3 for r ≥ 0.
2. r·log(1/r) ≤ 1053/10⁴ for 0 < r ≤ 3/100. The maximum is at the right end, because r·log(1/r) increases up to r = 1/e, and (3/100)·log(100/3) < 0.10520.
3. 16^v ≥ 1 + Lv + L²v²/2 for v ≥ 0, with L = log 16 > 27725/10⁴ (convexity of the exponential).

**The certificates are conditional on these three.** Numbers 2 and 3 are used close to their limits: with log 16 taken as 2.7 instead of 2.7725, the certificate for Lemma 2 fails.

## 4. Independent agreement

The same five statements were posed to a decision procedure for the first-order theory of real closed fields (Z3's nlsat, which works in exact rational arithmetic), as the negation of each statement under its hypotheses. All five came back **unsat**: no real numbers falsify them. Two further queries confirm that the hypotheses are needed — dropping S ≤ R² from Lemma 1 makes the negation satisfiable, and so does widening Lemma 4 to r ≤ 5/100.

This is agreement from a second, unrelated method. It is **not** a kernel-checked proof: the solver is a trusted binary that emits no proof term, so the integer certificates in `certify95.py` remain the thing to read. The solver is not needed to re-run them.

## 5. What was attempted and could not be done here

A formalization in Lean 4 was the first choice, because it gives a kernel-checked proof rather than a trusted decision. **The toolchain could not be installed:** the workspace network refuses the downloads. The work is therefore the integer certificates above, which need nothing but Python.

Formalizing Lemma 1 in Lean remains a small job for anyone who has the toolchain. The statement is the one in section 2, and the proof is the identity plus two sign conditions (ab ≤ 1 and the case ab = 1).

## 6. Checks

| Check | Result |
|---|---|
| Five certificates | all pass; see the receipt |
| Eight deliberate changes: an extra term in an identity, a negative term in an expansion, the constant 28/25, the interval widened to r ≤ 5/100, the margin removed, slope 3.78, log 16 taken as 2.7, the telescoping identity plus one | all rejected |
| Normal and `-O` output | identical |
| Independent decision procedure | agrees on all five, and on the two cases that must fail |

## 7. What this does not cover

- **The lemmas are certified only at their polynomial cores.** The reductions to those cores, the operator-theoretic steps of Review 89 (Theorem B), the estimates of Reviews 85, 88, 90, 91 and 93, and Theorem D of Review 94 are **not** covered.
- Lemma 1 is the one that everything else rests on, and it is now the best-checked statement in the chain. That says nothing about the rest.
- No second reviewer and no external review of this note.
- The checked homogeneous endpoint stays at β ≤ 17/50. The hypothesis H(ℓ) and the continuum mass gap remain **OPEN**.
