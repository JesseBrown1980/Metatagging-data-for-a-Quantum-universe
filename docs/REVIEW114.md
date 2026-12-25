# Review 114 — four repairs from the audit

**Class: four repairs.** Each was found by an adversarial agent review, not by the author of the
review it repairs. **No true theorem is withdrawn**, and nothing is closed.

## 1. F1 — Theorem Z3, composed for the first time

Theorem Z3 of Review 110 is the result that whole range points at: *the chain closes under one
hypothesis*. Its receipt carries `evidence=COMPOSED_AND_CERTIFIED`. Here is everything that stood
behind it:

    need(REGISTERED_E2[0]*1000 < GAP_RATIO[1]*REGISTERED_E2[1], "the gap arithmetic is inconsistent")

That is `359000 < 10000000` — one comparison between two constants. The five links it claims to
compose were **literal text in a format string**. Nothing read them and no control could break them.

Carrying the composition out:

| | |
|---|---|
| departure bound `d` (Review 110, corrected) | `3244683/16000000` |
| comparison ratio `r = (1+d)/(1−d)` (Lemma N) | `19244683/12755317` |
| cap on `exp(e)` (Lemma Z0) | `1036553/10⁶` |
| **largest admissible reference box number** | **`7957/10⁶`** |
| registered threshold | `359/10000` |

So the chain, actually composed through Theorem J, **demands a box number about 4.5 times tighter than
the registered threshold**. That is not a small bookkeeping point: every statement of the form "the box
number is inside the registered threshold, therefore the chain closes" is too weak by that factor. The
format string concealed it.

## 2. F2 — Theorem L needs the anchor its own proof uses

Theorem L is stated for a blocking kernel that is "a product over sites of one and the same factor".
Its proof writes that kernel as `∏ⱼ k(Vⱼ, u_{jb})` — each factor reading **its own block**. The
anchoring is not decoration. On a six-site ring with one coarse site's factor reading across the
reflection plane:

* the **anchored** kernel keeps reflection positivity in **16 of 16** parameter sets;
* the **crossing** kernel loses it in **12 of 16**, the worst principal minor being
  `−1980891765812494080` with an everywhere-positive weight and a symmetric Gram.

So the sentence in Review 103 §2 — "The blocking used in Review 97 is a projected smearing followed by
decimation, which is a product over sites by construction" — is **withdrawn**. Review 97 records its
own stencil as reaching one fine link per step, and at a block-boundary plane that factor reads a fine
link on the far side. The positivity hypothesis of Reviews 101 and 102 is therefore **not** discharged
for the smeared blocking.

**Decimation is anchored**, and decimation is what Reviews 108 to 111 use. They are unaffected.

## 3. F3 — Lemma 3 of Review 89, repaired

Lemma 3 converts a longer time extent into `r → r^q`, and every round of every review in that chain
depends on it. Its appendix gives the logarithmic derivative of `ϱ/y` the sign of

    [(m−1)y/2]/[1+(m−1)y/2] + 2ϱ²/(1+ϱ²) − 2my²/(1+my²)

and justifies it with "≥ 0 since `ϱ² ≥ m²y² ≥ my²`". That reason covers the last two terms only. The
first term, written as positive, is in truth

    2(my − ϱ)/((1+my)(1+ϱ))

which is **non-positive**, precisely because `ϱ ≥ my` — which the same proof establishes two lines
earlier. At `m = 2`, `y = 1/10` the written term is `+0.047619` and the true one is `−0.021169`.

**The lemma is true.** The repair is two lines and is certified here at eight levels: both `(my, my²)`
and `(ϱ, ϱ²)` lie on one level set of `F(a,b) = 2log(1+a) − log(1+b)`, and along that level set
`ψ(a,b) = 2a/(1+a) − 2b/(1+b)` is strictly decreasing, so `ϱ ≥ my` gives the elasticity bound at once.
`ϱ` is a quadratic surd, so it is handled by exact rational enclosure rather than evaluated.

This must be fixed in **Review 82 and in Review 89's appendix together**.

## 4. F4 — laws certified at exponents the chain never uses

Review 98 certifies M3 and M4 at `r = 2q−1 ∈ {3,5,7,9,11}`, that is at **whole-number** `q` from 2 to
6. The one place the project says they are applied is Lemma 2 of Review 82, implemented as
`side(r, n)`, whose own docstring reads `q = (n+1)/n` and which is called only with `n ≥ 2`. So the
exponents used run from `64/63` to `3/2`. **The two sets are disjoint.**

Worse, Review 98's proof of M3 chains `Tr(Aʲ) ≤ t·Tr(Aʲ⁻¹)` from `j = q` down to `j = 2`, which needs
`q` to be a whole number and does not extend to a rational one.

**Nothing downstream is wrong.** M4 is Hölder with exponents `2q−1` and `(2q−1)/(2q−2)`, and M3 is
monotonicity of Schatten norms; both hold for every real `q ≥ 1`. What is withdrawn is the claim that
they were *certified* in general: "M3 and M4 in general" in §6, and "laws closed" in the bridge ledger.
M4 is certified here at the exponents actually used, on 110 instances across ten values of `n`.

## 5. Scope

* No true theorem is withdrawn. Theorem L stands for anchored kernels; Lemma 3 stands with a repaired
  proof; M3 and M4 are true at every exponent.
* The frozen receipts of Reviews 89, 97, 98, 103 and 110 are **not rewritten**.
* The composed chain is **tighter** than the registered threshold by about a factor of four and a half,
  and whether that tighter target is reachable is **open**.
* M3 at rational `q` is a written proof here, **not certified**.
* No status promotion. `YM4-LANDING-R94` and `YM4-BRIDGE-R89` stay CONDITIONAL, the checked
  homogeneous endpoint stays at **β ≤ 17/50**, and the continuum mass gap stays **OPEN**.
* Written by an AI and checked by the same AI, prompted by a different AI reading the work cold.
  **No second reviewer, no human review and no external review are recorded.**
