# Review 126 — replay targets, fixed before import

**Classification, fixed before import: CORRECTION OF A PUBLISHED RESULT.** By an adversarial agent
review of the repository at `7c0a8ce3`, carried out on the operator's instruction and verified here
independently before any of it was accepted.

Two decade constants of Review 110's Theorem Z1 are withdrawn, and the leading blocked coefficient of
Reviews 109 and 111 is corrected. The frozen receipts of Reviews 109, 110 and 111 are not rewritten:
the corrected programs are shipped here beside the proof and their new receipts stand next to the old
ones. Every departure still meets its requirement after the correction. The checked endpoint
beta <= 17/50 is untouched, and this does not advance the open question.

## What is proved

The disk factor for a flat patch of A plaquettes is `1/d^(A-1)`, not `1/d^E` with E the internal link
count. The two differ by the interior vertex count `(W-1)(H-1)`, which is zero exactly on a strip —
which is why every strip control in Reviews 109, 110 and 111 passes while the formula is wrong.

The proof uses Schur orthogonality and nothing else: no character gluing identity, no cubature rule and
no spherical design. After the E internal integrations the integrand is a product of Kronecker deltas,
and its value is `d` raised to the number of closed index loops, counted here by union-find.

No division operator and no rational-number library appears in any program here.

## Expected outputs, frozen before the programs

| `review126/close110c.hbp` | `a3914a560bde40d6348bcf66a1101c819406ffa00698c1ff32844d1b9e962087` |
| `review126/close110c.py` | `62a0f1e6c33c1907bd6c8a3e3a55f8db55494c0f8ddc475e1146cf475530043c` |
| `review126/disk126.hbp` | `8ad0782acb60b09c35393b92bc3a162b08fdca367387215bc52acb484218fab0` |
| `review126/disk126.py` | `a2df65fb24b85065557f8b781a20851a0948edf7583fa6b743b9fce1bd9e4491` |
| `review126/four109c.hbp` | `9d0c5d3391c9303495b9cb67c90ed1a9aead33a91b56b9c721a119342a0f25ad` |
| `review126/four109c.py` | `8bf3e529952f0c13d8575bc329e9c7e17f3a59a8f46b382518a765bf96fe881b` |
| `review126/sharp111c.hbp` | `4b88cd5645e714694951572403128a6c33aad16d41420ef1d9225eab106e5073` |
| `review126/sharp111c.py` | `8f4792f26942c8999cb08a4177ed04567ccbd02d7df2207d07c7915285de86ae` |

## Negative controls

Nine source mutations and one receipt tamper, all ten caught. Three of the nine restore the superseded
exponent in each corrected program and are rejected by that program's own frozen self-test, so the
correction is load-bearing and not decorative. A control never changes a passing run.
