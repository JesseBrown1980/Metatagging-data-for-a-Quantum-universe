# Review 94: replication targets and expected output (frozen before import)

Date: 2026-12-24.

**Status: Post-exploration replication, not a prospective prediction.**

This file and `review94/land94.hbp` are committed before the Review 94 program, test, workflow or note is in this repository. CI checks that order.

## Subject and class

**CONDITIONAL NOTE.** It states what is missing for the continuum mass gap (hypothesis H(ℓ) of Review 89), and proves two statements about carrying that hypothesis to a coarse lattice: Lemma 1 (blocking keeps the partition function) and Theorem D (a landing criterion, by Jensen's inequality). **It proves no case of H(ℓ) and no mass gap.** The checked homogeneous endpoint stays at **β ≤ 17/50**.

## Bytes to be imported

| File | SHA-256 |
|---|---|
| `review94/land94.py` | `d5a78ebb67dc0493b77455b13e6ee60c3e05a02c4f597c195edcd67aa715597b` |

## Frozen expected output

| Output | SHA-256 |
|---|---|
| `review94/land94.hbp` | `ec9353c0de478b36919ad05fca56ce99dff9b968326c917b8e21ba87f12708b1` |

## Targets

**P1 (Lemma 1).** In the Ising ring with T·b sites blocked to T sites, 96 cases over three block sizes, four bond weights and four kernels: the sum of the blocked weights equals the partition function of the fine ring, exactly.

**P2 (the Jensen step).** The weighted arithmetic–geometric mean inequality with the weights of the reference measure, compared as integers after raising both sides to the power of the reference partition function: 192 cases, no violation, 190 strict and 2 equalities.

**P3 (the exact form).** The same statement without Jensen is an **identity**, checked in 144 cases. It proves nothing by itself; the work is a bound for the ratio it contains.

**N1 (negative controls).** Six changes rejected: the wrong kernel normalisation, a missing kernel factor, the wrong ring length, a kernel that is not nonnegative, the reversed Jensen step, the wrong box size.

## Scope

- The model is an Ising ring. It has no gauge group and says nothing about SU(2); it tests the two statements, which do not use the group.
- The measurements of the note (where the blocked action lands, and what Jensen costs) are floating-point sampling. They stay outside this repository.
- **Review:** written by an AI and checked by the same AI. Sections 2 and 4 of the note were read by one outside AI, whose two clarifications are included. No human review of Review 94 is recorded.
- **The hypothesis H(ℓ) and the continuum mass gap are OPEN.**
