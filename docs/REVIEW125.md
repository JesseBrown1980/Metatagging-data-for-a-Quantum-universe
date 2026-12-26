# Review 125 — The analytic core, rebuilt from scratch

**Date.** 26 December 2026. **Class.** Independent re-derivation plus a margin map. **Status.**
DRAFT_CHECKED. **Review level.** Written by an AI and checked by the same AI, against prose written by an
AI and re-derived by a sibling AI. **No human review and no external review are recorded, and this review
does not supply one.**

## Why this exists

The project's largest unhedged risk is that Review 82 §§3–7 and Review 85 §§2–4 — the analytic core the
whole box-number route rests on — are verified only by AI. This review attacks that core rather than
packaging it for someone else.

## What was rebuilt, and what it found

**The census (J1).** The 2³ slice built site by site, states classified without reading the enumeration:
24 plaquettes, 12 winding lines, 18 **parallel** pairs splitting 12 neighbours and 6 diagonal, giving
`24*4 + 18*16 + 12*9 = 492`. The 48 cross-direction pairs are excluded because the centre acts by
`(-1)^n`, so they carry charge in both directions. The 2² slice gives 10 states summing to 84.

**The exponent chain (J2).** Four Rayleigh steps, exponents 4, 16, 64, 256, composing to
`H^256 C^-256 R^-64 P^-16 T^-4`.

**The normalisation (J3).** Plaquettes counted box by box — 24, 6, 20, 64, 192 — and
`256*24 − 256*6 − 64*20 − 16*64 − 4*192 = 1536`, exactly the 4⁴ torus count, so the factors cancel.

**The crossing-pair bound (J4).** From the quaternions: the sum of squares is
`16(a0²b0² + (a·b)²/3)`, bilinear after Cauchy–Schwarz, maximum at a corner, bound **16**.

**All four agree with what is published.**

## The margin map

Measured by replaying the repository's own exact scripts with the four 2⁴-torus weights inflated:

- **Review 82:** ≥ 20 % tolerance in every cell up to `beta = 0.4875`, collapsing to **0.1131 %** only in
  `[0.4975, 0.5]`.
- **Review 85:** ≥ 20 % up to `beta = 0.5387`, collapsing to **0.0684 %** only in `[0.5694, 0.57]`.

> **The exposure is a property of the last cell, not of the result.** The checked homogeneous endpoint
> `beta <= 17/50` sits in a cell with about twenty per cent of slack.

A small numerical slip costs **range**; a structural slip — a wrong constant or a missing term — would
break everything, and those are exactly what J1 to J4 rebuild and confirm.

## What this does not do

The charged-state censuses of Review 85 §3 are **not** independently verified here. The numeric chain is
not re-run. The margin map is a measurement, not certified by the program. **And the standing exposure is
not discharged: three AI readings are not a human reading.**

## Atlas

Node `YM4-CORE-R125`, status DRAFT_CHECKED, depends on YM4-BOUND-R101 and YM4-WINDOW-R124; it concerns
YM4-BOX-R82 and YM4-BOX-R85 but does not depend on them, since no node outside the proof-candidate chain
may. No status promotion; `YM4-LANDING-R94` and `YM4-BRIDGE-R89` stay CONDITIONAL and the checked
homogeneous endpoint stays at beta <= 17/50. The continuum mass gap stays OPEN.

## Replication

`review125/core125.py`, expected output `review125/core125.hbp`, targets frozen in
[`REVIEW125-REPLAY-TARGETS.md`](REVIEW125-REPLAY-TARGETS.md) before the program was imported. Integers
only. Eight negative controls, all rejected; eight source mutations replayed by the test, all caught.
