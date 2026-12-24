# Review 100: replication targets and expected output (frozen before import)

Date: 2026-12-24.

**Status: Post-exploration replication, not a prospective prediction.**

This file and `review100/model100.hbp` are committed before the Review 100 program, test, workflow or note is in this repository. CI checks that order.

## Subject and class

**CORRECTION OF A CORRECTION.** Theorem G: the procedure of Review 97 returns the box number of the fitted model **exactly**, and does not depend on the reference at all. Review 99's Corollary F2 — that the box number is not identified — is **withdrawn**: the fitted weight is a local weight with no constant term, and a constant added to a local action is proportional to the volume, hence to the torus height, and cancels. The landing reading of Review 97 **stays withdrawn**, now because nothing bounds the model's box-number error. Corollary F1 of Review 99 and Theorem E of Review 97 stand. No status changes, and the checked homogeneous endpoint stays at **β ≤ 17/50**.

## Bytes to be imported

| File | SHA-256 |
|---|---|
| `review100/model100.py` | `ef728a93a9dda58ac7e9b18a3c4e464b745bad60a270fbc747eb96e13d2329e5` |

## Frozen expected output

| Output | SHA-256 |
|---|---|
| `review100/model100.hbp` | `b46dcb5e34744da3b56e42321524880844357c2c0498368a54565ad65ba69ed4` |

## Targets

**P1 (Theorem G).** `E(γ) + 2 log ⟨exp Δ₂⟩₂ − log ⟨exp Δ₄⟩₄ = e_M` exactly: 432 cases, and the value does not move with the reference in 288 comparisons. No free constants.

**P2 (G1).** Corollary F2 of Review 99 is withdrawn: a local action has no free constant, its constant being proportional to the volume.

**P3 (G2).** The error of the procedure is the box-number error of the model. Fitting the pairwise model on a local expectation over an exact rational grid: **36 fits, of which 16 are off by more than one per cent** in the box number.

**P4 (G3, G4).** The landing reading of Review 97 stays withdrawn, for the reason above and not the one given in Review 99; Corollary F1 of Review 99 and Theorem E of Review 97 are unaffected.

**N1 (negative controls).** Six refusals: a reference weight that is not positive; a model weight that is not positive; the claim that the procedure returns the true box number rather than the model's; the claim that the procedure moves with the reference; the claim that the blocked weight is pairwise, so that no truncation happens; and the claim that the fitted model reproduces exactly the local expectation it was fitted on.

## Scope

- Theorem G says the procedure is exact about the model and silent about the difference between the model and the blocked weight.
- The frozen target files of Reviews 97 and 99 are left byte-identical, because the hosted checks pin them. They record the raw numbers, which are not in question, together with readings now superseded; this note is the correction.
- **Review:** written by an AI and checked by the same AI. No second reviewer, no human review, no external review.
- **The continuum mass gap is OPEN.**
