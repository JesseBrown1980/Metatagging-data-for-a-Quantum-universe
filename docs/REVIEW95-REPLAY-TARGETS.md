# Review 95: replication targets and expected output (frozen before import)

Date: 2026-12-24.

**Status: Post-exploration replication, not a prospective prediction.**

This file and `review95/certify95.hbp` are committed before the Review 95 program, test, workflow or note is in this repository. CI checks that order.

## Subject and class

**CERTIFICATES.** Integer certificates for the polynomial cores of the inequalities that Reviews 82 and 89 rest on. They certify those cores and nothing else: the reductions from each lemma to its core, and every other estimate in the chain, are **not** covered. No status changes, and the checked homogeneous endpoint stays at **β ≤ 17/50**.

## Bytes to be imported

| File | SHA-256 |
|---|---|
| `review95/certify95.py` | `84ca750880f7af0a9c4d948e3993b259899b110efe676b9d98284a350d0778e2` |

## Frozen expected output

| Output | SHA-256 |
|---|---|
| `review95/certify95.hbp` | `a6c92dbd898ed113fdabd42f1dc8b63699b530ae24cdab881bdc9661b4d6a8cf` |

## Targets

**P1 (Review 82, Lemma 1).** (1+b)²(1+a²) − (1+a)²(1+b²) = 2(b−a)(1−ab), a polynomial identity over ℤ with 4 monomials. It is what makes G(x) = (1+x)²/(1+x²) increase on [0,1].

**P2 (Review 82, Lemma 2).** q·16^{q−1} ≥ 1 + 377(q−1)/100 for 1 ≤ q ≤ 2, certified by Bernstein coefficients on [0,1] of degree 3; the smallest is 500000 against a scale of 2·10⁸.

**P3 (Review 82, Lemma 3).** 2ϱ²(1+my²) − 2my²(1+ϱ²) = 2(ϱ² − my²) as an identity, and the expansion mY²k + 2mYs + s² with no negative coefficient.

**P4 (Review 89, Lemma 4).** H(r) ≤ 29/25 for 0 < r ≤ 3/100, certified by Bernstein coefficients on [0,1]² of degrees 5 and 1; the smallest is 1452940350 against a scale of 6·10¹⁰.

**P5 (Review 89, Theorem A).** The telescoping identity behind Σ_{k≥s} 1/k² ≤ 1/(s − ½).

**N1 (negative controls).** Eight changes rejected: an extra term in an identity, a negative term in an expansion, the constant 28/25, the interval widened to r ≤ 5/100, the margin removed, slope 3.78, log 16 taken as 2.7, and the telescoping identity plus one.

## Scope

- Three transcendental inputs are hypotheses, not certified here: log(1+r) ≤ r − r²/2 + r³/3; r·log(1/r) ≤ 1053/10⁴ on (0, 3/100]; and 16^v ≥ 1 + Lv + L²v²/2 with L = log 16 > 27725/10⁴.
- A decision procedure for real closed fields was run on the same five statements as an independent cross-check. It is **not** part of the certificate and is not needed to replay it; the program uses integer arithmetic only and no solver.
- A Lean 4 formalization was attempted first and could not be installed in the workspace.
- **Review:** written by an AI and checked by the same AI. No second reviewer, no human review, no external review.
- **The continuum mass gap is OPEN.**
