# Review 118 — The band is a factorial, and the levels stop at six

**Date.** 26 December 2026. **Class.** Correction with a structural limit. **Status.** DRAFT_CHECKED.
**Review level.** Written by an AI and checked by the same AI, prompted by a different AI reading the work
cold. No human review and no external review are recorded.

## Why this exists

Review 107 discharged the structural part of hypothesis (B1) of Review 106 — that the level-`m` band of
the model lies inside `[beta^m / sigma, beta^m]` — for the single-plaquette weight `exp(b chi_{1/2})`. It
computed `beta = c_1/c_0`, checked `sigma beta < 1` with `SIGMA = 2`, and reported that the band condition
holds for every coupling below the value it printed.

**That check is at level one.** The band is a statement about every level, and nothing in Review 107 looks
above level one. This review computes the band the model actually has.

## What it finds

**The width at level `m` is `m!`, not a constant.** Over every partition of `m` the product of `c_{n_i}/c_0`
is largest at the spread partition (`beta^m`) and smallest at the single-part partition (`c_m/c_0`, about
`beta^m/m!`). Both extremes are certified by enumeration. `SIGMA = 2` is right at levels one and two and
**wrong from level three on**.

**The levels stop at six.** The grading needs `m! beta < 1`. At the `beta = 1/439` that Reviews 105, 106
and 107 all use this holds to `m = 5` and fails at `m = 6`. Separating all 192 levels of the slice would
need a coupling below `1/192!`, a denominator of 357 decimal digits. **The grading exists on a bounded
range of levels, not on the slice.**

**Lemma V1's factor is 19, not 340 and not 77.** Review 106 published 340; Review 116 corrected it to 77
at `SIGMA = 2`. Both are withdrawn. At the levels Review 106 runs the honest figure is **19**, and at
level five it is **3**.

**Lemma W2's premise is false, and the volume returns as `sqrt(N)`.** A plaquette whose four links all sit
at `n = 0` raises the level by four, so it does not act as the identity; on the side-4 slice with one
excited link, 188 of the 192 plaquettes touch no excited link and every one of them still moves the state.
What Review 107's program certifies is the incidence count, which is true and is pure lattice geometry.
The vacuum-to-level-4 block has one entry per plaquette with orthogonal images, so the constant of (A2)
carries the volume as its **square root**.

**Review 117's closing claim is withdrawn.** Its receipt carries `last_of_the_audit_open_items=YES`. The
audit's findings on Reviews 105 to 107 carried six serious items; Review 117 closed one. The frozen
receipt is not rewritten — the withdrawal stands beside it, as Review 112 stands beside Review 111.

## What this does not say

It does **not** say the spectral gap fails. A gap between level zero and level one is a statement about
the bottom of the spectrum, and bands overlapping at level six do not touch it. What it does say is that
Theorem S of Review 105, which sums over all levels, cannot take its level decomposition for granted above
level five. **No replacement for that tail is supplied here.** That is the open question this leaves.

## Replication

`review118/band118.py`, expected output `review118/band118.hbp`, targets frozen in
[`REVIEW118-REPLAY-TARGETS.md`](REVIEW118-REPLAY-TARGETS.md) before the program was imported. Integers
only. Eight negative controls, all rejected; six source mutations replayed by the test, all caught.
