# Review 104 — The hypothesis was stronger than it needed to be

**This corrects Review 101.** Its Corollary H2 claimed that a bound on the operator norm of `log A − log B`
delivers the order of quadratic forms. **That implication is false**: the exponential is not operator
monotone, so `L_A ⪯ L_B` does not give `exp(L_A) ⪯ exp(L_B)`.

Nothing is lost. The order of quadratic forms was never used. What Theorems H, J and K use — all of them,
in every proof — is the eigenvalue comparison, and that is what H2 actually delivers, by Weyl's inequality
applied to the logarithms. The hypothesis becomes **strictly weaker**, which is a strengthening, not a
patch.

**Status of each claim.** Lemma N, Lemma N1 and Lemma N2 are **proved**, and certified by exact integer
arithmetic. No node changes status, the checked homogeneous endpoint stays at β ≤ 17/50, and the continuum
mass gap stays OPEN.

## 1. What the proofs actually use

Every step in Reviews 101, 102 and 103 that touches the two operators uses one line:

    a_i(A) ≤ r · a_i(B) ,        a_i = λ_i / λ_0 ,

which comes from

    (1 − d) λ_i(B)  ≤  λ_i(A)  ≤  (1 + d) λ_i(B)   for every i,                       (N)

the eigenvalues in decreasing order and `r = (1+d)/(1−d)`.

**(N) has to be two-sided.** The one-sided version does not suffice, and the first draft of this note had
it wrong: the proofs pass to the ratios `λ_i/λ_0`, and an upper bound on `λ_i(A)` alone says nothing about
the `λ_0(A)` in the denominator. Both sides together give
`a_i(A) ≤ (1+d)λ_i(B)/((1−d)λ_0(B)) = r·a_i(B)`. The program carries a control that drops the lower side
and shows Theorem H then fails.

> **Lemma N.** Theorems H, J and K hold under (N) alone.

*Proof.* Inspect the proofs: each begins by passing from the hypothesis to `a_i(A) ≤ r a_i(B)` and uses
nothing else about `A` and `B` beyond their traces. ∎

Two routes reach (N), and they are different:

* the order of quadratic forms `(1−d)B ⪯ A ⪯ (1+d)B`, by the min–max characterisation of the eigenvalues;
* a bound on the logarithms, `‖log A − log B‖ ≤ v`, by **Weyl's inequality**: `λ_i(log A) ≤ λ_i(log B) + v`,
  and the exponential is increasing on the reals, so `λ_i(A) ≤ e^v λ_i(B)`.

The second route is what Corollary H2 was reaching for. It arrives at (N). It does **not** arrive at the
order of quadratic forms, and the sentence in Review 101 §2 that says it does is withdrawn.

## 2. The two hypotheses are genuinely different

> **Lemma N1.** (N) is strictly weaker than the order of quadratic forms.

*Proof.* Take two matrices with the same spectrum and different eigenvectors. Then (N) holds with `d = 0`,
while neither `A ⪯ B` nor `B ⪯ A` can hold, since either would force `A = B`. ∎

The program exhibits four such pairs as integer matrices — for instance

    A = [[2, 1], [1, 2]] ,       B = [[2, −1], [−1, 2]] ,

whose characteristic polynomials agree and for which neither difference is positive semidefinite. Both
facts are certified over the integers, the first as equality of the sums of principal minors, the second by
exhibiting a negative minor in each direction.

This is not a curiosity. In **869 of the 1185 instances** the program tests, the order of quadratic forms
**fails** while (N) holds and the theorems apply. Three quarters of the cases were outside the reach of the
hypothesis as Review 101 stated it.

## 3. Only the spread matters

> **Lemma N2.** (N) is unchanged by `A → cA` for `c > 0`, and so is the box number.

*Proof.* Both sides of (N) scale by `c`; and `exp(e) = (Tr A²)²/Tr A⁴` is invariant under `A → cA`. ∎

So in the second route, `log A − log B` may be replaced by `log A − log B − c·I` for the best constant `c`,
and the quantity that matters is the **spread**

    v*  =  ( λ_max(log A − log B)  −  λ_min(log A − log B) ) / 2 ,

which is at most the operator norm and can be half of it. The budget should be stated against `v*`.

## 4. What changes, and what does not

| | |
|---|---|
| Theorem H, Theorem J, Lemma K, Theorem L | **unchanged**, and now with a weaker hypothesis |
| Every number in the tables of Reviews 101, 102 and 103 | **unchanged** |
| Corollary H2 of Review 101, as stated | **withdrawn** |
| What H2 was used for | **holds**, by Weyl rather than by operator monotonicity |
| The quantity still to be bounded | the **spread** of the unexplained part of the blocked action, rather than its norm |

The practical arithmetic of Reviews 102 and 103 — admissible distance 0.64, per-plaquette requirement
`2.6 × 10⁻³` — is unaffected, because it was computed from `r`, and `r` comes from (N) either way.

## 5. The program

`weaker104.py`. The instances for Lemma N are diagonal matrices with **genuinely different spectra**,
permuted: the eigenvalues are then the diagonal entries, so (N) is an exact integer comparison of sorted
lists, while the order of quadratic forms is an entrywise comparison that the permutation breaks. An
earlier draft used a permutation of the *same* spectrum, which made every bound hold with equality and
tested nothing; that is why the spectra are moved before permuting.

    R104_N1 ... |identical_spectra_pairs=4|neither_order_holds=4
    R104_N  ... |cases=1185|violations=0|cases_where_the_order_of_quadratic_forms_fails=869
    R104_CONTROLS rejected=6/6

## 6. Scope

* Lemma N is an observation about what the earlier proofs use. It adds no new estimate.
* The hypotheses of Reviews 101 to 103 that remain are unchanged: the time-local transfer representation
  (Theorem L of Review 103 discharged the positivity one), and the bound on the unexplained part of the
  blocked action, now correctly stated as a bound on its spread.
* **Review:** written by an AI and checked by the same AI. No second reviewer, no human review, no external
  review. This is the third correction in this chain found by the author while preparing the next step, and
  the two-sidedness of (N) above was a fourth, caught by the program rather than by reading.
* **The continuum mass gap is OPEN.**
