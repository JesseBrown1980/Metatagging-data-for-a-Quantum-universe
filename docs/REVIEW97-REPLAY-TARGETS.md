# Review 97: replication targets and expected output (frozen before import)

Date: 2026-12-24.

**Status: Post-exploration replication, not a prospective prediction.**

This file and `review97/gap97.hbp` are committed before the Review 97 program, test, workflow or note is in this repository. CI checks that order.

## Subject and class

**LANDING, EXACT COST.** Theorem E: the amount by which the right-hand side of Theorem D of Review 94 exceeds the true box number is exactly the gap between the arithmetic and the geometric mean of `W_4 / R_4` in the reference measure on the **four-slice** torus, and nothing else. Theorem E and its three corollaries are **proved**; the program checks them by exact integer arithmetic in the solvable model of Review 94. No status changes, and the checked homogeneous endpoint stays at **β ≤ 17/50**.

The measurement reported in the note is **floating point, outside the certificate path**, and is no part of any proof.

## Bytes to be imported

| File | SHA-256 |
|---|---|
| `review97/gap97.py` | `ee31241137e13bb50277764e65a5069cc0c6ddca1795b904210da83a68d6aba2` |

## Frozen expected output

| Output | SHA-256 |
|---|---|
| `review97/gap97.hbp` | `6240f3ad1ae270205a995e9f84151891a1587ea8dbdf3f89984a5d5d1d92c03a` |

## Targets

**P1 (the identity).** `e(2b) = E(γ) + 2 log ⟨exp Δ₂⟩₂ − log ⟨exp Δ₄⟩₄` for every coupling and every normalised kernel: 96 model cases, reached by two routes through the program that agree.

**P2 (Theorem E).** The loss of Theorem D equals the four-slice mean gap: the same 96 cases, 95 strict and 1 equality.

**P3 (E1).** The two-slice torus is used exactly and contributes nothing to the loss; proved, and carried by the same 96 cases.

**P4 (E2).** Adding a constant to `Δ`, which is the constant `c_T` of Review 94, does not move the loss: 8 shifts.

**P5 (E3).** The loss vanishes exactly when `W_4 / R_4` does not depend on the coarse configuration: 12 cases.

**P6 (size of the loss in the model).** The loss exceeds one per cent in 93 of the 96 cases and one tenth in 82; it never reaches a factor of two. **These counts are about the Ising ring and are not evidence about Yang-Mills.**

**N1 (negative controls).** Six changes rejected: a kernel that does not sum to one over the coarse variable; a reference weight that is not positive; the geometric mean taken with equal weights instead of the reference measure; the claim that the arithmetic mean never exceeds the geometric mean; the claim that a mixing kernel loses nothing; and a reference changed in shape rather than by a constant, which does move the loss.

## Measured, not proved

The note records a floating-point measurement at `β = 2.30` on `16⁴` blocked twice to `4⁴`. Frozen here so that the numbers in the note cannot drift:

| blocking | coarse coupling γ | Jensen term | exact term | loss |
|---|---|---|---|---|
| one smearing, α = 0.1 | 0.0407 ± 0.0018 | 0.0142 ± 0.0051 | 0.0015 ± 0.0013 | 0.0127 ± 0.0053 |
| one smearing, α = 0.2 | 0.0803 ± 0.0019 | 0.0370 ± 0.0096 | −0.0007 ± 0.0022 | 0.0377 ± 0.0098 |
| one smearing, α = 0.3 | 0.1527 ± 0.0019 | 0.1603 ± 0.0185 | 0.0023 ± 0.0038 | 0.1580 ± 0.0189 |
| two smearings, α = 0.2 | 0.2169 ± 0.0020 | 0.3512 ± 0.0256 | 0.0061 ± 0.0046 | 0.3451 ± 0.0260 |
| one smearing, α = 0.45 | 0.3371 ± 0.0021 | 0.8604 ± 0.0406 | −0.0036 ± 0.0094 | 0.8639 ± 0.0417 |
| one smearing, α = 0.6 | 0.5640 ± 0.0037 | 3.8921 ± 0.1820 | 0.0707 ± 0.0886 | 3.8214 ± 0.2024 |

The exact term is the same in all six rows, as the identity requires, while the Jensen term spans a factor of 270.

The only proved input used alongside these numbers is the first cell of `review82/half82.py`, already in this repository: for every γ in (0, 1/4], `exp(e(2)) − 1 ≤ 435507/10⁹`, hence `E(γ) ≤ 436/10⁶`.

## Scope

- **One spacing is not all spacings.** The hypothesis of Theorem B of Review 89 is the box inequality at one physical size for every small spacing; the measurement is at a single spacing with a fixed number of blocking steps. Theorem B stays OPEN and Review 94 stays CONDITIONAL.
- The measurement fits the coarse action in a basis of twelve loop operators. The Jensen term settles as that basis grows, which is evidence of convergence inside the family and **not** a bound on what lies outside it.
- Positivity of `W_T` for the real blocking kernel, which Theorem D asks for, is not established here.
- **Review:** written by an AI and checked by the same AI. No second reviewer, no human review, no external review.
- **The continuum mass gap is OPEN.**
