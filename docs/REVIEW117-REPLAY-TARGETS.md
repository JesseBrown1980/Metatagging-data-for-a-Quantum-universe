# Review 117: replication targets and expected output (frozen before import)

This file and `review117/stale117.hbp` are committed before the Review 117 program, test, workflow or note is in this repository. CI checks that order.

## Classification, fixed before import

| Class | Atlas node | Rule |
|---|---|---|
| **HOUSEKEEPING CORRECTION**, the last of the audit's open items. Four receipts say something their results do not support | `YM4-STALE-R117` | Status DRAFT_CHECKED. Its scope must say that **no theorem is withdrawn and no conclusion changes**, that **every defect is in what a receipt says, not in the result**, and that it **does not advance the open question**. **No status promotion**; `YM4-LANDING-R94` and `YM4-BRIDGE-R89` stay CONDITIONAL and the checked homogeneous endpoint stays at **beta <= 17/50** |

**How these were found.** By an adversarial agent review of Reviews 75 to 111 on 25 December, not by the author.

**Review level.** Written by an AI, checked by the same AI, prompted by a different AI reading the work cold. No human review and no external review are recorded.

## Bytes to be imported

| File | SHA-256 |
|---|---|
| `review117/stale117.py` | `532f773ac8cb1b6915b0ede3f15726a7c201b8b4f43b2b5da984851e42357501` |

## Expected output

| Output | SHA-256 |
|---|---|
| `review117/stale117.hbp` | `05c73388621104d2dbc1ae6426e4139c9f78bc77c9b6a20852fd51c6d4049e4c` |

`-O` is byte-identical. No division operator and no rational-number library.

## The four

| | Review | Finding | Does a conclusion move? |
|---|---|---|---|
| J1 | 108, 109 | still name the target Review 110 superseded: `ALPHA = 4436565/10^6`, requirement `3436565/16000000` | **No** - all eleven published departures clear the corrected `3244683/16000000`, smallest headroom **22-fold** |
| J2 | 105 | the level sum stops at `LEVELS = 4` with nothing bounding the tail | **No** - summed to `N = 192` the bound holds and the largest admissible alpha is **unchanged**; the whole tail beyond level four is `1224160140` parts per `10^18` of the budget, and beyond level eight under one part per `10^18` |
| J3 | 91 | section 5 quotes `x <= 0.006873` where the last cell certifies `6886540/10^9` | **No** - a displayed upper bound claiming more than was proved |
| J4 | 85 | the evidence table says `recon85.py` gives "the same numbers from separate code" | **No** - it gives `41434071/10^9` where `reach85.py` gives `41584/10^6`; the targets document already records the difference |

## Mutations

Ten run, **all ten caught**. One first attempt had to be replaced: disabling the settling assertion outright cannot be caught, because removing a check that passes never changes a passing run. It was replaced by a mutation that makes the claim **false** - tightening the settling tolerance from one part in `10^18` to one in `10^40` - which is caught.
