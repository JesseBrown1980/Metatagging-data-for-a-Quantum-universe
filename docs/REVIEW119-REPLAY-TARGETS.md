# Review 119: replication targets and expected output (frozen before import)

This file and `review119/chain119.hbp` are committed before the Review 119 program, test, workflow or note is in this repository. CI checks that order.

## Classification, fixed before import

| Class | Atlas node | Rule |
|---|---|---|
| **REPAIR THAT CLOSES A HOLE**. Review 106 applied its Theorem V0 twice without establishing the second application's hypothesis; the chaining is closed here by an explicit bootstrap, and three further defects in its receipt and controls are corrected | `YM4-CHAIN-R119` | Status DRAFT_CHECKED. Its scope must say that **the chaining is closed for the instances Review 106 runs, at its own constants, by an exhibited witness and not in closed form**, that **the quadratic term is not load-bearing in the certificate**, and that **no conclusion of Review 106 moves**. **No status promotion**; `YM4-LANDING-R94` and `YM4-BRIDGE-R89` stay CONDITIONAL and the checked homogeneous endpoint stays at **beta <= 17/50** |

**How these were found.** By an adversarial agent review of Reviews 75 to 111 on 25 December, not by the author. This review takes up three of the six serious items that review raised against Reviews 105, 106 and 107, together with its finding on two controls.

**Review level.** Written by an AI, checked by the same AI, prompted by a different AI reading the work cold. No human review and no external review are recorded.

**Classification, fixed before import.** This is a repair. It closes a hole in a written proof and does not advance the open question.

## Bytes to be imported

| File | SHA-256 |
|---|---|
| `review119/chain119.py` | `6af852209a82950c335c44ef3eac5bc5c1d989cd9c150c9068b6ad74056fca68` |

## Expected output

| Output | SHA-256 |
|---|---|
| `review119/chain119.hbp` | `1166af517b621b6f99a931a8e58444398235f87b88ced695bb8c74045740567e` |

`-O` is byte-identical. No division operator and no rational-number library. The helpers inherited from Review 106 are copied unchanged so that the instances, the seed and the bands are identical.

## What is certified

### C1 — the chaining, closed by a bootstrap

Review 106 reaches its window by applying Theorem V0 twice: once to split the levels below `m` from the rest, once to split level `m` from the levels above. The second split's lower bound `d2` is valid only if the eigenvalue already lies in the unperturbed level-`m` window — which is what that split is meant to establish — and the first split assumes `t <= hi_m` while the theorem's own conclusion places `t` only in `[lo_m - shift, hi_m + shift]`. **The hypothesis was assumed, not derived.**

The repair: the shift is the least fixed point of

```
F(d)  =  sum_i  r_i / (d_i - d)
```

over the splits that actually exist, and `F` is increasing on `[0, min_i d_i)`, so a fixed point below any integer `w` with `F(w) <= w` exists. The program exhibits the **least** such `w` for every level of every instance, as one exact integer inequality with the denominators cleared:

```
sum_i  r_i  prod_{j != i} (d_j - w)   <=   w  prod_j (d_j - w)
```

| quantity | value |
|---|---|
| instances | 30 |
| levels per instance | 4 |
| chainings certified | **120** |
| largest witness | **7** |
| smallest level gap | **14863** |
| largest witness as a share of its gap | 470 per 10^6 |

A witness of zero would certify nothing, so the program also requires some coupling to be non-zero and the witness to be at least one — with the inequality the right way round, `w = 0` forces every coupling to vanish. That rail is what makes the direction of the inequality load-bearing; without it the certificate is blind to a reversal.

### C2 — the couplings d1 and d2 ignored

`row_cap` is a row sum of the **diagonal** block only, so the off-diagonal blocks between two levels both below `m` — which move `spec(A_{<m})` — are not covered by `d1`, and likewise above `m` for `d2`. The program measures that push and re-runs the bootstrap with each gap reduced by it, checking in each case that the reduction was actually applied.

| quantity | value |
|---|---|
| chainings recertified against reduced gaps | **120** |
| gaps actually reduced | 120 |
| largest ignored push | **3632** |
| largest share of its own gap | 244365 per 10^6 |
| largest witness against the reduced gaps | **8** |

The omission is real and larger than it first appears — up to a quarter of the gap at the tightest level — and **no conclusion moves**: the bootstrap closes against the reduced gaps as well.

### C3 — the quadratic term is not load-bearing in the certificate

Review 106 describes its engine as a Schur complement used twice, a second-order effect. Forcing that term to zero and leaving only the hygiene constant certifies exactly as many instances:

| window | certified | skipped | violations |
|---|---|---|---|
| `r1//d1 + r2//d2 + 2` | 120 | 0 | 0 |
| **quadratic zeroed, shift = 2** | **120** | **0** | **0** |

The algebra of the note is correct. What the certificate tests is the window, not the order of the term that produces it.

### C4 — the alpha the receipt assumed

Review 106's receipt line `hypothesis_S3_of_review_105=PROVED_FROM_LOCALITY_IN_THE_LEVEL` **is withdrawn**: nothing in `levels106.py` computes `alpha` or checks `1 + c m eps + K eps^2 <= alpha^m`.

The step does go through, and it is supplied here. With `alpha = 1 + c eps + K eps^2` the inequality `(1 + x + y)^m >= 1 + m x + y` holds for all `m >= 1` and `x, y >= 0`, certified over a grid of 20 integer-pair points and levels 1 to 8 — 160 cases, 112 of them strict. **Level one is the binding case and is an equality**: `alpha^1 - 1` has no room for the quadratic unless `alpha` absorbs it, which is exactly the bookkeeping the note does not do.

### C5 — two controls replaced by one exact witness

Both of Review 106's V0 controls chose a `t` that is not an eigenvalue of `A` at all, so neither witnessed anything about Theorem V0. They are replaced by one matrix that does:

```
A = [[3, 2], [2, 0]]     eigenvalues exactly 4 and -1
```

At `t = -1`: `dist(t, spec P) = 4`, `||R||_F^2 = 4`, so the **first-order reading `dist(t, spec P) <= ||R||` is false at a genuine eigenvalue**, and the quadratic reading holds **with equality**. The same matrix shows the strict inequality in V0 cannot be weakened to `>=`, since `>=` would exclude an eigenvalue that is really there. Theorem V0 declines, as it must.

## Negative controls

Eight, all rejected.

| Control | What it claims |
|---|---|
| `BOOTSTRAP_WITHOUT_THE_GAP_ROOM` | a witness at the level gap satisfies the inequality |
| `WITNESS_NOT_LEAST` | the step below the witness is also a fixed point |
| `IGNORED_PUSH_IS_ZERO` | row_cap covers the couplings between levels |
| `QUADRATIC_CHANGES_THE_COUNT` | the quadratic term changes what is certified |
| `ALPHA_WITHOUT_THE_QUADRATIC` | alpha = 1 + c eps covers level one |
| `ALPHA_STRICT_AT_LEVEL_ONE` | level one is a strict inequality |
| `WITNESS_T_NOT_AN_EIGENVALUE` | Review 106's own t = 63 is an eigenvalue |
| `WITNESS_QUADRATIC_STRICT` | the witness clears the quadratic reading strictly |

Six source mutations are replayed by the test, all caught. Three mutations tried during construction were **weakenings that can never bite** — relaxing `w < gap` to `w <= gap`, dropping the C2 reduction, and widening an off-by-one — and two of those exposed genuine blindness in this program, which was repaired before freezing. A mutation that only removes a passing check never changes a passing run.

## What is not claimed

C1 closes the chaining for the instances Review 106 runs, at its own constants. The witness is **exhibited, not derived in closed form**, so this is not a proof of the chaining for an arbitrary graded operator. C3 is a measurement of what the certificate tests, not a claim that the quadratic structure is absent from the mathematics.
