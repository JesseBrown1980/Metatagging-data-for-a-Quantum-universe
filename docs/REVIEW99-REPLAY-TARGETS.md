# Review 99: replication targets and expected output (frozen before import)

Date: 2026-12-24.

**Status: Post-exploration replication, not a prospective prediction.**

This file and `review99/ident99.hbp` are committed before the Review 99 program, test, workflow or note is in this repository. CI checks that order.

## Subject and class

**CORRECTION.** Theorem F: a coarse action known only up to an additive constant on each torus determines the box number of the **fitted model**, not of the fine theory, and the difference is exactly that constant. Since score matching never fixes it, the measurement in sections 5 and 6 of Review 97 does not bound the box number of the four-dimensional theory. **That reading is withdrawn.** Theorem E of Review 97 is proved and untouched, and by Corollary F1 every loss recorded in Reviews 94 and 97 stands. No status changes, and the checked homogeneous endpoint stays at **β ≤ 17/50**.

## Bytes to be imported

| File | SHA-256 |
|---|---|
| `review99/ident99.py` | `ab6bd4f56c531495669f64b5fb320ac0888243cfab372207e0299b38fde4aaf5` |

## Frozen expected output

| Output | SHA-256 |
|---|---|
| `review99/ident99.hbp` | `48e03a806a8f23d3c33054bd2bd15f01ae140105c85d8dbbb23257d5dd39cb8b` |

## Targets

**P1 (Theorem F).** `2 log ⟨exp Δ₂⟩₂ − log ⟨exp Δ₄⟩₄ = e_M − E(γ)`, with `e_M` the box number of the model: 480 model cases.

**P2 (not identified).** The measured box number moves when the normalisation moves: 384 comparisons, **moved in 384, agreed in 0**.

**P3 (Corollary F1).** The loss is the same under every normalisation: the same 384 comparisons, identical in all.

**P4 (Corollary F2).** The landing reading of Review 97 section 5 is withdrawn; Theorem E of Review 97 and the loss tables of Reviews 94 and 97 are unaffected.

**N1 (negative controls).** Six refusals: a normalisation that is not positive; a reference weight that is not positive; the claim that the loss moves with the normalisation; the claim that the measured box number does not move; Theorem F asserted against the true box number instead of the model's; and Lemma 1 asserted false.

## Measured, not proved; floating point, outside the certificate path

Three blocking steps on `32⁴` at `β = 2.45` and `β = 2.50`, which reach very nearly the physical coarse spacing that two steps at `β = 2.30` reach, give a fitted coarse plaquette coupling of `−0.0017 ± 0.0053` and `−0.0045 ± 0.0043` against `0.0407 ± 0.0018` for two steps. The coarse coupling of this kernel is set by the number of steps, not the spacing reached. Both runs were stopped at a third of their intended length.

## Scope

- Theorem F says the measurement did not test the box inequality. It says nothing about whether the inequality holds.
- The frozen target files of Review 97 are left byte-identical, because the hosted checks pin them. They record the raw numbers, which are not in question, together with the reading now withdrawn.
- **Review:** written by an AI and checked by the same AI. No second reviewer, no human review, no external review.
- **The continuum mass gap is OPEN.**
