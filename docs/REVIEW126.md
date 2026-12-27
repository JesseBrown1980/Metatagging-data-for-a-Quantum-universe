# Review 126 — the disk factor is 1/d^(A−1), and two thresholds of Review 110 are withdrawn

**Classification: CORRECTION OF A PUBLISHED RESULT.** Found by an adversarial agent review of this
repository at `7c0a8ce3`, carried out on the operator's instruction. Verified here independently —
by Schur orthogonality and union-find loop counting, touching none of that review's machinery — before
any of it was accepted. [Replay targets](REVIEW126-REPLAY-TARGETS.md), frozen before the programs.

> **Corrected by Review 127, 27 December 2026.** The proof and every number here stand. Four statements
> were wrong and are corrected in place below: why the error survived, whether Review 117's smallest
> headroom moves, what was changed in the shipped programs, and which headroom columns matched. Also, the
> receipt of `sharp111c.py` still prints the superseded formula; `sharp111d.py` replaces it. See
> [Review 127, section 8](REVIEW127.md).

## 1. The error

Reviews 109, 110 and 111 compute the leading blocked coefficient of a flat minimal surface as

```
rho_n^A / (n+1)^E        A = plaquettes of the patch,  E = its INTERNAL LINKS
```

The exponent is wrong. The correct one is the number of **gluings**, which is **A − 1**.

| patch | review | A | E | interior vertices | stored exponent | true exponent | stored is too small by |
|---|---|---:|---:|---:|---:|---:|---|
| 2 × 2 | 109, 110 | 4 | 4 | 1 | 4 | **3** | d |
| 3 × 3 | 111 | 9 | 12 | 4 | 12 | **8** | d⁴ |

At `d = 2` the 2 × 2 factor moves from `1/16` to `1/8`, and the 3 × 3 factor from `1/4096` to `1/256`.

**Why it survived.** `E − (A−1)` is exactly the interior vertex count `(W−1)(H−1)`, which is **zero on
a strip**, so the comparison with Review 108's one-dimensional decimation could not show it. The programs'
own self-tests did use the 2 × 2 and 3 × 3 patches, but they pinned the values the wrong formula gives. The
formula was never compared with an independent integral on a patch with an interior vertex.

## 2. The proof

`disk126.py` uses **one** identity, Schur orthogonality for a d-dimensional irreducible unitary
representation:

```
integral R_ij(U) conj(R_kl(U)) dU  =  delta_ik delta_jl / d
```

On an orientable patch every internal link carries `R` once and `R`-conjugate once, in the two faces it
separates, so each internal link is integrated by this identity alone. After the `E` integrations the
integrand is a product of Kronecker deltas, whose value is `d` raised to the number of closed index
loops. So the patch integral is `d^L / d^E`, with `L` counted by union-find over the `4A` index slots.

The computation gives `L = E − A + 2` for every patch up to 5 × 5, hence a normalised factor of
`d^(L−E−1) = 1/d^(A−1)`. **No character gluing identity, no cubature rule and no spherical design is
used anywhere** — which is what makes this independent of the review that reported the error.

The same loop count serves every irreducible representation at once, because `d` enters only as a
symbol.

## 3. What is withdrawn

**Review 110, Theorem Z1 — both decade constants.**

| from `rho = 1/55` | published | corrected |
|---|---|---|
| after one step, below | `10⁻⁸` | **`10⁻⁷`** |
| after two steps, below | `10⁻³³` | **`10⁻³²`** |

The first is **unreachable, not merely tight**: with the corrected factor the leading term alone is
`1/(8 · 55⁴) = 1/73205000 ≈ 1.37 × 10⁻⁸`, which already exceeds `10⁻⁸` before any remainder is added.
No tightening elsewhere can recover it.

**What survives is the shape of Z1, not its constants.** The region `rho ≤ 1/55` is still absorbing,
each step still strictly decreases the suppression, by the same certificate. All of Z1, constants
included, still rests on the relative remainder that Review 112 records as open.

## 4. What does not change

Every departure Reviews 109, 110 and 111 publish **still meets its requirement** after the correction.
The headroom falls by the expected factor and nothing fails:

| review | largest departure, published | corrected | headroom | meets requirement |
|---|---|---|---|---|
| 109 (Y4, at 1/100) | `32589132086343425820/10³⁰` | `65178265168143005805/10³⁰` | ÷2 | YES at every coupling |
| 110 (Z2, at 1/55) | `4146224921493810047907/10³⁰` | `8292450050634525667991/10³⁰` | 48910199 → 24455099 | YES at every probe |
| 111 (B3, at 1/60) | `2790101122247180467453350272181903456096/10⁶⁰` | `44641617955954887704888156025310212372983/10⁶⁰` | ÷16 | YES at every probe |

Review 117's J1 — that every published Review 108 and 109 departure clears the corrected requirement —
**still holds**. Its five stored Review 109 constants move with the correction. Its smallest headroom, 22,
does not: it comes from Review 108.

**The checked endpoint `β ≤ 17/50` is untouched.** It comes from Review 72 and the character series;
nothing in `blocked()` enters it.

Reviews 112 through 125 do not carry the factor. Review 108 is a one-dimensional decimation — a strip —
and is unaffected.

## 5. What is not claimed

This fixes one factor in the leading term of two blocked coefficients. It says nothing about
non-minimal surfaces, omitted representations, or interactions between plaquettes, and the relative
remainder that **Review 112 records as OPEN remains OPEN**. No node changes status. `YM4-27S`,
`YM4-27`, `YM4-Q10` and the continuum stay OPEN. The continuum mass gap remains OPEN, and this review
does not advance it.

## 6. The receipts are not rewritten

The frozen receipts of Reviews 109, 110 and 111 record what those reviews certified when they were
published, and the workflows pin them. They are left exactly as they are. The **corrected programs are
shipped here instead** — `four109c.py`, `close110c.py`, `sharp111c.py`, each the original with the
exponent fixed, the self-test that pinned the wrong values updated, a note added to its header and, in
`close110c.py`, the two decades weakened — and their new receipts stand beside the old ones so the
difference is on the record rather than buried in a rewrite.

Three of the nine negative controls restore the superseded exponent in each corrected program; each is
rejected by that program's own frozen self-test. The correction is load-bearing.

## 7. Provenance

The error was found by an adversarial agent review supplied by the operator on 27 December 2026, which
also supplied a replay script. **That script was not run as evidence and is not imported.** The claim
was re-derived here from scratch by a different method, and the recomputed departure values were then
compared against the ones that review reported: the departures agree digit for digit. The headroom columns
agree for Reviews 110 and 111. Review 109's differ, because that review measured against the later cap.
That agreement is a check on both, not a dependency of this one.
