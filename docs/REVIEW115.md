# Review 115 - three certificates that cannot see what they claim to witness

**Class: audit result**, companion to Review 113. It withdraws no theorem and closes nothing.

Review 113 gave the test for a **control**: it is vacuous if it fires on untampered input. The items
here are **certificates** - checks the program is supposed to pass - and they need a second test:

> **A certificate is blind if its verdict does not move when the thing it claims to witness moves.**

A blind certificate can pass on every instance and still carry no information about its own claim.

## 1. G1 - the determinant Review 114 left queued

Review 114 computed determinants by cofactor expansion, and flattening the alternating sign changed no
verdict, because every verdict there was decided at order two, where the recursion is never entered.
That was recorded rather than fixed, because fixing it would have changed the program's output.

Fixed here. The determinant is cross-checked against the **Leibniz expansion over permutations**,
which shares no code with the recursion. The two agree on all 60 matrices of orders three to five, and
with the self-check in place the flattened sign is caught **58 of 60** times - against **0 of any**
before.

This is the remedy Review 106 adopted when it met the same situation.

## 2. G2 - Review 97's second route

Review 97 prints `routes=2` for a statement about the gap between the **arithmetic** and the
**geometric** mean of a weight ratio. The first route reads the geometric mean. The second never does:
it compares the bound-to-truth ratio with the arithmetic mean alone. In Review 97 both are methods on
one object that carries `gm_power`, and only the first looks at it.

Over 150 pairs, corrupting the geometric mean moved the first route's verdict **43 times** and the
second's **0 times**. So `routes=2` is not two confirmations of the stated claim. The identity itself
is correct and is not in question.

## 3. G3 - Review 102's Lemma J0 counter

Review 102 prints `instances=851` for Lemma J0, *the trace sequence is log convex so S4 is at most S2*.
What it checks is

    Tr B^2 * Tr B^6 >= (Tr B^4)^2   and   Tr B^4 * Tr B^8 >= (Tr B^6)^2

and those hold for **every** real symmetric matrix, by Cauchy-Schwarz on the eigenvalues at even
powers. They say nothing about the ratios lying in `[0, 1]`, which is the hypothesis the docstring
says they witness. Here the check passed on all 150 instances - including all 150 where that
hypothesis fails against a different anchor.

**Lemma J0 is true.** With the ratios taken against the largest eigenvalue, `S4 <= S2` always holds,
and that is checked directly here. What does not follow is that the printed count is evidence for it.

## 4. Scope

* No theorem is withdrawn. Lemma J0 is true, Review 97's identity is correct, and Theorem D of
  Review 94 was refereed and holds.
* The frozen receipts of Reviews 97, 102 and 114 are **not rewritten**.
* What changes is what their counts mean.
* No status promotion. `YM4-LANDING-R94` and `YM4-BRIDGE-R89` stay CONDITIONAL, the checked
  homogeneous endpoint stays at **beta <= 17/50**, and the continuum mass gap stays **OPEN**.
* Written by an AI and checked by the same AI, prompted by a different AI reading the work cold.
  **No second reviewer, no human review and no external review are recorded.**
