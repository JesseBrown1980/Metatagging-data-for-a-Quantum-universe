# Review 117 - four receipts that do not match what they certify

**Class: housekeeping correction**, and the last of the audit's open items. It withdraws no theorem,
changes no conclusion, and closes nothing. **Every defect here is in what a receipt or a note says
about a result, not in the result.**

## 1. J1 - Review 110 corrected forward only

Review 110 corrected the budget of Reviews 105 and 106 from `4436565` to `4244683` millionths, and so
the requirement on one blocking step from `3436565` to `3244683` over sixteen million. It applied that
correction **forward only**.

Reviews 108 and 109 still carry `ALPHA = (4436565, 1000000)` in their programs **and in their frozen
receipts**, and derive the superseded requirement from it. Two certificates measure themselves against
a target that has been withdrawn.

**Nothing fails.** All eleven departures those reviews publish clear the *corrected* requirement, and
the smallest headroom over all of them is **22-fold**. What is wrong is the target they name.

## 2. J2 - the level sum was truncated without a tail bound

Theorem S of Review 105 bounds a sum over excitation levels, and the program sums only to
`LEVELS = 4`. Nothing bounded the rest. There are at most `N = 192` plaquettes, so the honest sum runs
to `m = N`.

Summed that far:

* the bound still holds;
* **the largest admissible alpha is unchanged to the grid unit** - still `4436565`;
* the whole tail beyond level four is `1224160140` parts per `10^18` of the budget, about `1.2e-9`;
* what lies beyond level eight is under **one part per `10^18`**.

An explicit majorant is supplied here and shown to dominate the exact tail:

    sum_{m>M} (n x)^m / m!  <=  (n x)^(M+1) / (M+1)! * (M+2)/(M+2 - n x)

so the truncation is now **certified rather than assumed**. It was harmless; it was simply unbounded.

## 3. J3 - a quoted bound tighter than its certificate

Section 5 of Review 91 quotes `reach91.py` as giving `x <= 0.006873` on its last cell. The frozen
receipt's last cell gives `6886540/10^9`. The quoted figure claims **more than was proved**, by about
fourteen parts in a million. A displayed upper bound must be rounded **up**.

## 4. J4 - an evidence table claiming agreement that does not hold

The evidence table of Review 85 describes `recon85.py` as giving "the same numbers from separate code".
It does not: the largest `exp(e2)-1` it reports is `41434071/10^9` where `reach85.py`'s receipt gives
`41584/10^6`. The file's own targets document already records that the two differ. Only the table says
otherwise.

## 5. Scope

* **No theorem is withdrawn and no conclusion changes.**
* The frozen receipts of Reviews 85, 91, 105, 108 and 109 are **not rewritten**; this review stands
  beside them.
* No status promotion. `YM4-LANDING-R94` and `YM4-BRIDGE-R89` stay CONDITIONAL, the checked
  homogeneous endpoint stays at **beta <= 17/50**, and the continuum mass gap stays **OPEN**.
* Written by an AI and checked by the same AI, prompted by a different AI reading the work cold.
  **No second reviewer, no human review and no external review are recorded.**
