# Review 116 - Lemma V1 of Review 106, corrected

**Class: correction.** It takes nothing back from Theorem V0, Theorem V or Lemma V2 of Review 106, and
nothing from any other review. It closes nothing.

The error was found by an adversarial agent review on 25 December, not by the author of Review 106.
It is the **oldest** of that audit's findings to be repaired - Reviews 112 to 115 all addressed things
found after it.

## 1. H1 - the two sides were solved at different values

Lemma V1 states the condition in which the number of plaquettes survives:

    sigma * beta * (1 + c M eps)  <  1 - c m eps

Both occurrences are the **same distortion** counted over different sets: `c M eps` extensively over
`M = 192` plaquettes, `c m eps` over `m = 3` levels. They are proportional, locked at `M/m = 64`, and
a solution must move them together.

The program does not. It bisects the left-hand `c M eps` as a free variable while the right-hand
`c m eps` stays frozen at the instance value `3/1000`:

    inner = grid - LEVELS*CONST*grid*EPS[0]//EPS[1]      # fixed before the search begins
    ...
    if sigma*bn*(grid+mid)*grid < bd*grid*inner:         # only `mid` varies

The answer it returns, `217841499/10^6`, therefore asserts a left-hand distortion about **1134 times**
the right-hand one it was solved against - for two quantities that cannot differ by more than 64.

## 2. H2 - the reported value is above a ceiling that holds at every coupling

Solved with one `eps`, the condition gives

    c M eps  <  M (1 - sigma beta) / (sigma beta M + m)

which **rises to `M/m = 64` as `beta` falls to zero, and never reaches it**. The reported `217.8`
exceeds `64`. So it was unattainable at **any** coupling, not merely at the model's - checked here at
six couplings from `1/439` down to `1/10^9`.

## 3. H3 - the defensible values

| coupling | Review 106 | corrected |
|---|---|---|
| `1/439` (the model) | `217841499/10^6` | **`49326278/10^6`**, exactly `83904/1701` |
| `1/16` (the instance) | `6975999/10^6` | **`6222222/10^6`**, exactly `2688/432` |

## 4. H4 - the gain is real and remains large

Against the old triangle-inequality allowance of `64/100`:

| | gain |
|---|---|
| Review 106 reported | about **340-fold** |
| **corrected** | about **77-fold** |
| strictly symmetric reading | about 1.5-fold |

The note's own table writes the quantity as `N eps` with `N = 192`, which commits it to the extensive
reading, so **77** is the figure this correction adopts. The symmetric reading is recorded so that the
choice is visible rather than assumed.

A seventy-seven-fold gain over the triangle inequality is a large and genuine improvement. What is
withdrawn is its size, not its existence.

## 5. Scope

* **Theorem V0, Theorem V and Lemma V2 of Review 106 are untouched.**
* **No later review consumes this number.** It appears only in Review 106's own note, targets, receipt
  and atlas entry - checked across both repositories.
* Review 106's frozen receipt is **not rewritten**; this review stands beside it.
* No status promotion. `YM4-LANDING-R94` and `YM4-BRIDGE-R89` stay CONDITIONAL, the checked
  homogeneous endpoint stays at **beta <= 17/50**, and the continuum mass gap stays **OPEN**.
* Written by an AI and checked by the same AI, prompted by a different AI reading the work cold.
  **No second reviewer, no human review and no external review are recorded.**
