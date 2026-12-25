# Review 108 — The one-plaquette departure, computed

**Date.** 24 December 2026. **Class.** Computation of the last input. **Status.** DRAFT_CHECKED.
**Review level.** Written by an AI and checked by the same AI. No second reviewer, no human review and no
external review are recorded.

## What this is

Review 107 discharged the structural part of every hypothesis of Review 106 and left exactly one input:
**the size of one term on one plaquette** — how far the blocked weight departs from the fitted
single-plaquette model. Being a one-plaquette quantity, it can be **computed** rather than assumed. This
note computes it, exactly, with integers.

The computation is possible because of the character expansion: on SU(2) every class function is its
character series, and **every group integral becomes rational arithmetic on the coefficients.**

## Lemma X1 — the characters are orthonormal

The integral of `χ_n` over SU(2) is 1 for the trivial representation and 0 otherwise; hence the integral
of `χ_a χ_b` is 1 exactly when `a = b`. Certified by expanding the product in the Chebyshev basis of
Review 107 and reading off the trivial coefficient — **289 pairs**, orthogonality checked and not assumed.

## Lemma X2 — the convolution rule

Convolution multiplies the character coefficients and divides by the dimension, so one decimation step
takes `c_n` to `c_n²/(n+1)`. This is the standard consequence of Schur orthogonality; it is stated and
used, and its **algebra is certified** here: the rule is associative, and the delta with coefficients
`n+1` is its unit.

## Theorem X3 — the departure, computed

Write `ρ_n = c_n/c_0`. After one decimation step `ρ_n^block = ρ_n²/(n+1)`. Fit the single-plaquette model
by matching `ρ_1`. Since `|χ_n| ≤ n+1` on SU(2), the departure obeys

    ε  ≤  D / (1 − M),    D = Σ_{n≥1} (n+1)|ρ_n^block − ρ_n^fit|,
                          M = the larger of Σ_{n≥1}(n+1)ρ_n over the two.

Every quantity is an exact rational with a certified truncation, and every ratio is carried as a pair of
integer bounds, so **each number below is a certified interval, not an estimate.**

| fine coupling | fitted coarse coupling | departure `ε` at most | headroom |
|---|---|---|---|
| 1/20 | 1248/10⁶ | 3/10⁶ | 79480× |
| 1/10 | 4983/10⁶ | 14/10⁶ | 16056× |
| 1/5 | 19738/10⁶ | 205/10⁶ | 1053× |
| 1/4 | 30617/10⁶ | 504/10⁶ | 427× |
| 1/3 | 53597/10⁶ | 1635/10⁶ | 131× |
| 1/2 | 115642/10⁶ | 9131/10⁶ | 23.5× |

## Corollary X4 — the comparison

Reviews 105 and 106 require `1 + 4mε ≤ α` with `α ≤ 4436565/10⁶` and `m ≤ 4` (four links to a plaquette,
four levels), that is

    ε  ≤  3436565/16000000  ≈  0.2148 .

**The computed departure meets the requirement at every coupling tested**, by a factor between 23 and
79,000. This is asserted in the program, not merely printed: a control tightens the requirement and the
program fails.

## What is not claimed

**The blocking computed here is decimation along one direction**, where the blocked weight is an exact
convolution and the character algebra closes. **The full four-dimensional blocking of the Wilson action is
not computed here.**

So this discharges the last input **in a model**, and shows that the method reaches a *number* rather than
an assumption. It does **not** discharge it for four-dimensional Yang–Mills, and the continuum mass gap
remains **OPEN**.

The ledger now reads:

| review | what was left open | kind |
|---|---|---|
| 101–104 | `ε ≤ 0.0033`, worsening as `1/N` | numerical, global |
| 105 | a bound per excitation | weaker, still spectral |
| 106 | three hypotheses on an abstract graded space | structural, volume-free |
| 107 | the size of one term on one plaquette | local, one number |
| **108** | **that number, for the four-dimensional blocking** | **computed in a model; not yet in 4D** |

**Every conclusion of Reviews 101 to 107 is unchanged.** `YM4-LANDING-R94` stays CONDITIONAL and the
checked homogeneous endpoint stays at `β ≤ 17/50`.

## The check

Integers only: no floating point, no division except exact floor division, no square roots, no solver.
`python3 -I -X utf8 block108.py` and the same with `-O` produce byte-identical output, frozen as
`block108.hbp`. Seven negative controls, all rejected: two different characters claimed non-orthogonal;
convolution claimed to divide by nothing; the departure claimed small with the model left at the fine
coupling; the truncation claimed exact with no tail; the requirement claimed met at a coupling where the
character series is out of control; two separated intervals claimed to have no gap; and a ratio's bounds
claimed equal.
