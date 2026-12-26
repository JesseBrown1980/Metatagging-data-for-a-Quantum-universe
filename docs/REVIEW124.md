# Review 124 — The per-excitation route's coupling window

**Date.** 26 December 2026. **Class.** Negative result about a route's range, and a withdrawal.
**Status.** DRAFT_CHECKED. **Review level.** Written by an AI and checked by the same AI. No human review
and no external review are recorded.

## Why this exists

Review 123 found the per-excitation route exhausted at box-number scale five, and suggested the blocking
chain might supply the weakening needed to go further. **That suggestion was backwards, and it is
withdrawn here.**

## What it finds

**The budget target is coupling-independent.** Review 105's `x = 19803/10^6` is fixed by
`(1+x)^2 <= 1 + 1/25` and the threshold alone — which is what makes Review 123's bisection legitimate.

**The window narrows as the slice grows.** Widest Wilson beta is `571/10^4` at side 2, falling to
`51/10^4` at side 10, with `beta = c_1/c_0` recomputed from the expansion at every step. It is the same
at truncation 12, 20, 40 and 60, so it is a property of the model and not of the cut.

**The project's own couplings are outside it at every slice size.** The checked endpoint `17/50` and the
proof-candidate top `33/50` are inadmissible on every slice — 5.9x and 11.5x beyond the widest window,
16.8x and 32.7x beyond Review 107's own slice. The window lies **strictly inside** the box-number route's
registered range, so **nothing certified is lost**.

**So the two sides move apart.** Review 123 certified that the required coupling grows as `s^(3/2)`; this
review certifies that the admitted coupling shrinks as the slice grows. Both from the same budget. **No
physics input is needed to see it.**

**And the continuum direction is worse.** `s` is a lattice size at fixed physical box, so large `s` means
small spacing, which by asymptotic freedom means large Wilson beta — further from the window. That step
is a **stated physical input, not certified here**, and the previous paragraph does not rest on it.

## What this does not say

Reviews 105, 106 and 107 are **not wrong**. Their theorems stand. What is established is the range in
which they are available. The box-number route is untouched. Nothing here says the mass gap is out of
reach — it says one route cannot be used to extend the other.

## Atlas

Node `YM4-WINDOW-R124`, status DRAFT_CHECKED, depends on YM4-ROUTES-R123, YM4-CLUSTER-R105 and
YM4-CHARS-R107. (`YM4-BOX-R85` was listed here when this note was first merged; the 4D atlas forbids a
node outside the proof-candidate chain from depending on a member of it, so the dependency was dropped
before the node was registered. No claim of this review relied on it.) No status promotion; `YM4-LANDING-R94` and `YM4-BRIDGE-R89` stay
CONDITIONAL and the checked homogeneous endpoint stays at beta <= 17/50. The continuum mass gap stays
OPEN.

## Replication

`review124/window124.py`, expected output `review124/window124.hbp`, targets frozen in
[`REVIEW124-REPLAY-TARGETS.md`](REVIEW124-REPLAY-TARGETS.md) before the program was imported. Integers
only. Nine negative controls, all rejected; seven source mutations replayed by the test, all caught, and
one mutation recorded as non-discriminating with the reason itself certified.
