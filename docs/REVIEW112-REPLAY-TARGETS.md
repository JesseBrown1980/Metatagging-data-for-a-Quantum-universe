# Review 112: replication targets and expected output (frozen before import)

This file and `review112/correct112.hbp` are committed before the Review 112 program, test, workflow or note is in this repository. CI checks that order.

## Classification, fixed before import

| Class | Atlas node | Rule |
|---|---|---|
| **CORRECTION.** The coupling convention of Corollary B4 of Review 111, and Lemma B1 repaired | `YM4-CORRECT-R112` | Status DRAFT_CHECKED. Its scope must say that the suppression at the physical point is **below one**, that the window is **62** and not 124, that Lemma B1 is **weakened and not closed**, that the radius is **not recomputed here**, and that it **does not advance the open question**. **No status promotion**; `YM4-LANDING-R94` stays CONDITIONAL and the checked homogeneous endpoint stays at **β ≤ 17/50** |

**How this correction was found.** By an adversarial agent review of Reviews 108–111, not by the author of Review 111. The agent was asked to confirm that the criterion and the physical point are quoted in the same convention. They were not.

**Review level.** Written by an AI, checked by the same AI, and the error it corrects was found by a different AI reading the work cold. No human review and no external review are recorded.

## Bytes to be imported

| File | SHA-256 |
|---|---|
| `review112/correct112.py` | `345d2f5f184fdf9962af2e9fb946ab16c6d072ade041a69dd23310a64ae4da9d` |

## Expected output

| Output | SHA-256 |
|---|---|
| `review112/correct112.hbp` | `fe5de4dbea558706b8f5c00969ed839864c2e245d14de6116d83caa36a1cfb53` |

`-O` is byte-identical.

## What is withdrawn from Review 111

| Claim in Review 111 | Status |
|---|---|
| the suppression at the physical point is `1394932/10⁶`, above one | **withdrawn** — it is `958558/10⁶`, below one |
| at the physical point there is no suppression at all | **withdrawn** |
| the window is a factor of about 124 | **withdrawn** — it is **62** |
| the shared-link route gives nothing at all to the radius | **weakened** — nothing up to area six, a surviving per-plaquette factor from area seven |
| Lemma B2, the exact animal counts and the radius `18494/10⁶` | **stands** |
| Theorem B3, the side-three surface 9/24/12 and the departures | **stands** |

## Mutations that do not discriminate, recorded and not counted

| Mutation | Why it cannot be caught |
|---|---|
| `need(right[0] < right[1])` loosened to `<=` | the two sides are never equal: the corrected suppression is `958558/10⁶`, strictly below one, so strictness is never the thing being tested |

Nine further mutations are caught, including the two that the first draft missed and that the frozen pins on the reported suppressions and the window ratios were added to catch.
