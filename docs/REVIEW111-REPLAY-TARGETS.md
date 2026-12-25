# Review 111: replication targets and expected output (frozen before import)

Date: 2026-12-25.

**Status: Post-exploration replication, not a prospective prediction.**

This file and `review111/sharp111.hbp` are committed before the Review 111 program, test, workflow or note is in this repository. CI checks that order.

## Subject and class

**CONVENTION REPAIR AND TWO NEGATIVE RESULTS.** Review 109 computed the departure for a blocking of side **two** while the rest of the atlas is built on side **three**; this carries it over. It also tries twice to widen the convergence radius — the thing that would narrow the open window — and **both attempts fail**, which is recorded rather than discarded. **No conclusion of Reviews 101 to 110 changes**, no status changes, and the checked homogeneous endpoint stays at **β ≤ 17/50**.

## Bytes to be imported

| File | SHA-256 |
|---|---|
| `review111/sharp111.py` | `ef4fe2b23aca643d5c1809d6d2c9dbe576b53dbdee0948733b86f8847762dc42` |

## Frozen expected output

| Output | SHA-256 |
|---|---|
| `review111/sharp111.hbp` | `31aa3a169a96bfd26032a9d39e971eeb85e557c13120b1d05d95a20143e6e4b1` |

## Targets

**P1 (Lemma B1, a negative result).** The shared-link route to a wider radius is **false**. A link lies in six plaquettes, so five can meet along one; the least number of shared links in a connected animal is `0, 1, 1, 1, 1` at areas one to five, where the argument needed `0, 1, 2, 3, 4`. Certified by complete enumeration. The expansion parameter and the radius are unchanged.

**P2 (Lemma B2, a second negative result).** The exact animal counts are `1, 20, 458, 11132, 280175` against Fuss–Catalan bounds `1, 20, 590, 20540, 784245`. Measured growth about **25**, provable bound **54**. Using the exact counts moves the radius from `18452/10⁶` to `18494/10⁶` — **under one per cent** — because the radius is set by the tail and the measured ratios are **lower** bounds on the growth constant, not upper ones.

**P3 (Theorem B3).** The side-three minimal surface is **9 plaquettes, 24 links, 12 internal links**, so the leading coefficient is `ρ⁹/(n+1)¹²` where side two gave `ρ⁴/(n+1)⁴`. The corrected requirement `3244683/16000000` is met at six probes with headroom from `72682916716892457731` to `203494605284291888309607461473601`. A control checks side three beats side two at the same probe.

**P4 (Corollary B4).** The criterion reaches `18494/10⁶`; the physical point is `23/10`; the suppression there is at least `1394932/10⁶`, **above one**; the couplings differ by a factor of about **124**. Nothing here narrows that.

**N1 (negative controls).** Seven refusals inside the program: shared links claimed `A − 1`; an animal count moved; the radius claimed doubled; the side-three patch claimed to be side two; a probe claimed inside the radius when outside; side three claimed no smaller than side two; the suppression claimed below one. The test adds twelve changes to the program, each of which must break it.

## Sensitivity, recorded

Two candidate mutations — the dimension power and the area power in the minimal-surface weight — **did not discriminate at first**, because the headroom is twenty to thirty orders of magnitude. Structural assertions were added pinning that weight exactly: `1/4096` for `n = 1` and `1/531441` for `n = 2` at side three, `1/16` at side two, and `1/2097152` at suppression one half. Both now break the program and are counted.

## Scope

- **The radius is unchanged.** Both routes to widening it are closed, and the factor of about two of slack between the measured growth and the provable bound **cannot be taken** with these tools.
- The `b = 3` recomputation closes a convention mismatch and improves the numbers by ten to twenty orders of magnitude, but **does not advance the open question**.
- **Review:** written by an AI and checked by the same AI. No second reviewer, no human review, no external review.
- **The continuum mass gap is OPEN.**
