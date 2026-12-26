# Review 123 — The two routes do not meet, and the gap between them is one scaling law

**Date.** 26 December 2026. **Class.** Comparison of the two routes. **Status.** DRAFT_CHECKED.
**Review level.** Written by an AI and checked by the same AI. No human review and no external review are
recorded.

## Why this exists

The project maintains two routes to the gap at a blocking scale `s`. The **box-number** route works with
free energies of spatial tori of side `2s`. The **per-excitation** route of Reviews 105 to 107 works with
a transfer matrix on a spatial slice of the same geometry. Nothing in the repository had compared their
reach.

## What it finds

**They are the same geometry.** The slice at scale `s` carries `N = 3(2s)^3 = 24 s^3` plaquettes; at
`s = 2` that is 192, exactly Review 107's slice. (The identification is a stated modelling choice, not
proved here.)

**The per-excitation route is exhausted at `s = 5`.** At `beta = 1/439` the budget admits `alpha >= 1`
through `s = 5` (`N = 3000`) and fails at `s = 6` (`N = 5184`).

**The coupling it needs grows as `s^(3/2)`**, bracketed between `34 s^(3/2)` and `36 s^(3/2)`. This is
Review 120's `alpha ∝ N^(-1/2)` read backwards.

**So nothing in the repository certifies that the two routes meet.** Taking the floating-point
reconnaissance at face value — crossings near `s = 11` and `s = 13` — the shortfall is a factor of **17 in
volume**. Those crossing scales are **not certified**, and a control verifies no conclusion depends on
them.

**This does not say the routes cannot meet.** At `1/beta = 1640` the route does carry `s = 13` — a
control verifies it.

## The condition

> To carry scale `s`, the blocking chain must deliver a coupling at least as weak as about `35 s^(3/2)`.
> For `s = 13` that is `1/beta` of about **1640**, 3.7 times weaker than the `1/439` the reviews use.

Whether finitely many blocking steps deliver that is exactly **hypothesis (H)** — `YM4-27`, OPEN and
untouched. The comparison converts "do the two routes meet?" into a checkable condition on (H).

## Atlas

Node `YM4-ROUTES-R123`, status DRAFT_CHECKED, depends on YM4-VOLUME-R120, YM4-TAIL-R122, YM4-CHARS-R107
and YM4-REPAIRS-R114. No status promotion; `YM4-LANDING-R94` and `YM4-BRIDGE-R89` stay CONDITIONAL and
the checked homogeneous endpoint stays at beta <= 17/50. The continuum mass gap stays OPEN.

## Replication

`review123/routes123.py`, expected output `review123/routes123.hbp`, targets frozen in
[`REVIEW123-REPLAY-TARGETS.md`](REVIEW123-REPLAY-TARGETS.md) before the program was imported. Integers
only. Eight negative controls, all rejected; eight source mutations replayed by the test, all caught.
Two controls written first were vacuous and were replaced before freezing.
