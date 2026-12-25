# Review 110: replication targets and expected output (frozen before import)

Date: 2026-12-24.

**Status: Post-exploration replication, not a prospective prediction.**

This file and `review110/close110.hbp` are committed before the Review 110 program, test, workflow or note is in this repository. CI checks that order.

## Subject and class

**CORRECTION AND COMPOSITION.** The threshold used by Reviews 105 to 109 was **looser** than the registered requirement `e(2) ≤ 359/10000`; this corrects it and re-checks everything against the tighter number. It then proves the strong-coupling region is **absorbing**, and assembles the chain into one conditional theorem whose single hypothesis is stated exactly. **No conclusion of Reviews 101 to 109 fails**, no status changes, and the checked homogeneous endpoint stays at **β ≤ 17/50**.

## Bytes to be imported

| File | SHA-256 |
|---|---|
| `review110/close110.py` | `a8163d085ee2ff02c0d28830e14db2a84c161414eb4caad7e8e50bd48cf288ab` |

## Frozen expected output

| Output | SHA-256 |
|---|---|
| `review110/close110.hbp` | `f86c416cd53c4020a67b8f05bb4f0ecbbb7935f7be3fbabeeb8dd02488c095ce` |

## Targets

**P1 (Lemma Z0, the correction).** `exp(359/10000) ≤ 1036553/10⁶ < 1 + 1/25`, from the exponential series with a certified rational tail. The cap per excitation falls from `4436565/10⁶` to **`4244683/10⁶`** and the admissible departure from `3436565/16000000` to **`3244683/16000000`**, a tightening of about 5.6%. **Nothing fails.**

**P2 (Theorem Z1).** The region `ρ ≤ 1/55` is **absorbing**: one blocking step takes `ρ` to at most `ρ⁴/16` times one plus the polymer sum, which is strictly smaller. From the boundary, one step lands below `10⁻⁸` and two steps below `10⁻³³`.

**P3 (Theorem Z2).** The departure at six probes across the region, worst at the boundary: `4146224921493810047907`, `786938957560262026656`, `111806669125688555586`, `12349636930707551637`, `873631630913372389`, `16082311630685963` over `10³⁰` at `ρ` = 1/55, 1/60, 1/80, 1/120, 1/200, 1/439, with headroom `48910199`, `257698116`, `1813779885`, `16420943274`, `232126081891`, `12609672798098`. The last reproduces Review 109's figure at the same coupling.

**P4 (Theorem Z3).** The chain composed under the single hypothesis `ρ_k ≤ 1/55` for some `k`, with five named links and the registered threshold `359/10000` and ratio `835/1000`.

**N1 (negative controls).** Seven refusals inside the program: the old threshold claimed tighter; a step claimed to increase the suppression; the departure measured against the old requirement; a probe claimed inside the radius when outside; the exponential bound used as a lower bound; the region claimed wider than the radius; the polymer remainder claimed zero. The test adds twelve changes to the program, each of which must break it.

## Sensitivity, recorded

Two candidate mutations — dropping the exponential series tail, and using the wrong power of the dimension in the minimal-surface weight — **did not discriminate at first**, because the tail is negligible at this argument and the headroom is seven to thirteen orders of magnitude. Two structural assertions were added for exactly that reason: the series tail must be strictly positive, and the minimal-surface weight at unit suppression must be `1/16` for `n = 1` and `1/81` for `n = 2`. Both mutations now break the program and are counted.

## Scope

- **(H) is NOT proved here, and nothing here weakens it.** It is the statement that finitely many blocking steps from the bare coupling reach the strong-coupling region — the **remaining physics**, and open. This note makes no progress on it.
- Everything **downstream** of (H) is now proved or computed with explicit constants and headroom; (H) itself is untouched.
- The conditional scopes of the earlier nodes stand unchanged: `YM4-LANDING-R94` is CONDITIONAL, the polymer machinery of Review 105 is used rather than reproved, and Review 107 discharges the band structure for the single-plaquette model and not for the blocked weight.
- **Review:** written by an AI and checked by the same AI. No second reviewer, no human review, no external review.
- **The continuum mass gap is OPEN.**
