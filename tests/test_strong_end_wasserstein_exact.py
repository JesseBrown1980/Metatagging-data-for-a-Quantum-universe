"""Independent and adversarial checks for the Wasserstein (Kantorovich) rank-0 certificate."""
import unittest
from math import comb, factorial

import strong_end_wasserstein_exact as W
from strong_end_dobrushin_exact import radd, rat, rcmp, rmul, rneg


def poly_T(c):
    """(1 - s^2) c' - 3 s c, written independently."""
    out = [rat(0)] * (len(c) + 1)
    for j, x in enumerate(c):
        if j >= 1:
            out[j - 1] = radd(out[j - 1], rmul(rat(j), x))
        out[j + 1] = radd(out[j + 1], rmul(rat(-(j + 3)), x))
    return out


def trim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == rat(0):
        p.pop()
    return p


class StrongEndWassersteinTests(unittest.TestCase):
    def test_haar_moments_follow_the_recursion(self):
        m = rat(1)
        for k in range(30):
            self.assertEqual(W.mu(2 * k), m)
            self.assertEqual(W.mu(2 * k + 1), rat(0))
            m = rmul(m, rat(2 * k + 1, 2 * k + 4))

    def test_transverse_profile_solves_its_ode(self):
        # A = sum_k a_k (-z s)^k ;  s A' + (3 + z s) A = 1  <=>  (k + 3) a_k - a_(k-1) = 0 for k >= 1, 3 a_0 = 1
        a = [W.a_coeff(k) for k in range(40)]
        self.assertEqual(rmul(rat(3), a[0]), rat(1))
        for k in range(1, 40):
            # coefficient of (-z s)^k in s A' + 3 A is (k + 3) a_k; in z s A it is -a_(k-1): their sum must vanish
            self.assertEqual(radd(rmul(rat(k + 3), a[k]), rneg(a[k - 1])), rat(0))

    def test_parallel_polynomials_solve_the_recursion(self):
        C = W.ct_polys(24)
        D, D1 = W.d_series(24), W.d1_series(24)
        prev = None
        for k, c in enumerate(C):
            rhs = [D1[k], rneg(D[k])]
            if prev is not None:
                oms = W.one_minus_s2(prev)
                rhs = W.poly_add(rhs, [rneg(x) for x in oms])
            self.assertEqual(trim(poly_T(c)), trim(rhs))
            prev = c
        self.assertEqual(C[1], [rat(0), rat(-1, 12)])

    def test_solve_T_refuses_unsolvable_rhs(self):
        with self.assertRaisesRegex(ValueError, "solvability_failed"):
            W.solve_T([rat(1), rat(0), rat(0)])        # constant 1 has nonzero mean against (1 - t^2)^(1/2)

    def test_lemma_coefficients(self):
        T, P = W.lemma_T(), W.lemma_P()
        self.assertEqual(T["q"][2], rat(23, 3456))
        self.assertEqual(P["q"][2], rat(19, 1152))
        self.assertEqual(T["negative"], [])
        self.assertEqual(P["negative"], [])
        self.assertTrue(all(rcmp(x, rat(0)) >= 0 for x in T["q"] + P["q"]))

    def test_kappa_and_verdicts(self):
        W.kappa_check()
        self.assertEqual(W.wasserstein_verdict(rat(19, 100))[0], "MEASURED_PASS")
        self.assertEqual(W.wasserstein_verdict(rat(24, 125))[0], "MEASURED_PASS")
        self.assertEqual(W.wasserstein_verdict(rat(77, 400))[0], "MEASURED_FAIL")
        with self.assertRaisesRegex(ValueError, "beta_outside_lemma_range"):
            W.wasserstein_verdict(rat(97, 500))
        # 27 beta^2 < 1 is the exact threshold condition: 1/(3 sqrt 3) lies between 24/125 and 77/400
        self.assertLess(27 * 24 ** 2, 125 ** 2)
        self.assertGreater(27 * 77 ** 2, 400 ** 2)

    def test_tampered_profile_is_rejected(self):
        saved = W.a_coeff
        try:
            W.a_coeff = lambda k: rat(2, factorial(k) * (k + 1) * (k + 2) * (k + 4))
            with self.assertRaises(ValueError):
                W.lemma_T(12)
        finally:
            W.a_coeff = saved

    def test_tampered_pi_bound_breaks_kappa(self):
        saved = W.PI_UPPER
        try:
            W.PI_UPPER = rat(4)
            with self.assertRaisesRegex(ValueError, "kappa_tail_interval"):
                W.kappa_check()
        finally:
            W.PI_UPPER = saved

    def test_receipt_matches_committed_file(self):
        import pathlib
        want = pathlib.Path(__file__).resolve().parent.parent / "docs" / "STRONG-END-WASSERSTEIN-V1-RECEIPT.hbp"
        self.assertEqual("\n".join(W.exact_receipt()) + "\n", want.read_text())


if __name__ == "__main__":
    unittest.main()
