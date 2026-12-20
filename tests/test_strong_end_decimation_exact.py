"""Independent exact and adversarial checks for the rank-1 quarter-decimation certificate."""
import unittest
from itertools import product
from math import factorial

from strong_end_decimation_exact import (
    COVER, cover_check, decimated_alpha_bound, decimated_verdict, exact_receipt, exp_upper,
    integral_identity, is_S, lemma_H1, lemma_H2, plaquettes_through, semicircle_moments,
    staples, structure_check,
)
from strong_end_dobrushin_exact import activity, rat, rcmp, show


class StrongEndDecimationTests(unittest.TestCase):
    def test_one_S_link_per_site_and_direction_balance(self):
        self.assertEqual(sorted(COVER), sorted(product((0, 1), repeat=4)))
        self.assertEqual([sum(1 for v in COVER.values() if v == mu) for mu in range(4)], [4, 4, 4, 4])

    def test_cover_exact_on_tori(self):
        self.assertEqual(cover_check(2), (96, 96))
        self.assertEqual(cover_check(4), (1536, 1536))
        with self.assertRaisesRegex(ValueError, "torus_side_must_be_even"):
            cover_check(3)

    def test_cover_breaks_if_one_entry_is_changed(self):
        saved = COVER[(0, 0, 0, 0)]
        try:
            COVER[(0, 0, 0, 0)] = 0
            total, exact = cover_check(2)
            self.assertLess(exact, total)
        finally:
            COVER[(0, 0, 0, 0)] = saved
        self.assertEqual(cover_check(2), (96, 96))

    def test_cover_on_Z4_window_independently(self):
        # every plaquette with base point in {-1,0,1,2}^4 meets S exactly once
        for x in product(range(-1, 3), repeat=4):
            for mu in range(4):
                for nu in range(mu + 1, 4):
                    def sh(y, k):
                        z = list(y); z[k] += 1; return tuple(z)
                    pl = ((x, mu), (sh(x, mu), nu), (sh(x, nu), mu), (x, nu))
                    self.assertEqual(sum(1 for l in pl if is_S(l)), 1)

    def test_structure(self):
        self.assertEqual(structure_check(), (48, 6, 2, 15, 16))
        s = ((0, 0, 0, 0), 3)
        self.assertTrue(is_S(s))
        st = staples(s)
        self.assertEqual(len(st), 6)
        self.assertEqual(len({l for t in st for l in t}), 18)
        self.assertEqual(len(plaquettes_through(((0, 0, 0, 0), 0))), 6)

    def test_integral_identity_and_catalan(self):
        self.assertEqual(integral_identity(40), 40)
        m = semicircle_moments(4)
        self.assertEqual(m, [(1, 1), (1, 4), (1, 8), (5, 64)])

    def test_lemmas_H(self):
        self.assertEqual(lemma_H1(100), (100, (0,)))
        self.assertEqual(lemma_H2(100), (100, (0, 1)))

    def test_exp_upper_is_an_upper_bound_and_tight(self):
        # e^(1/2) = 1.6487212707...; check 16487212707/10^10 < bound < 16487212708/10^10 + tiny
        b = exp_upper(rat(1, 2))
        self.assertEqual(rcmp(rat(16487212707, 10 ** 10), b), -1)
        self.assertEqual(rcmp(b, rat(16487212708, 10 ** 10)), -1)
        with self.assertRaisesRegex(ValueError, "exp_argument_out_of_range"):
            exp_upper(rat(1))

    def test_rank1_verdicts(self):
        self.assertEqual(decimated_verdict(rat(9, 50))[0], "MEASURED_PASS")
        self.assertEqual(decimated_verdict(rat(23, 125))[0], "MEASURED_PASS")
        self.assertEqual(decimated_verdict(rat(37, 200))[0], "MEASURED_FAIL")
        # strictly improves on rank 0 (alpha <= 9 beta) wherever rank 0 passes
        for n in range(1, 60):
            beta = rat(n, 540)
            self.assertEqual(rcmp(decimated_alpha_bound(beta), rat(9 * n, 540)), -1)

    def test_activity_at_rank1_threshold(self):
        self.assertEqual(show(activity(9, 50)), "[0.044939,0.044940]")
        self.assertEqual(show(activity(23, 125)), "[0.045935,0.045936]")

    def test_receipt_rows(self):
        r = exact_receipt()
        self.assertIn("alpha_R<=((75/4)b^2+(693/8)b^4)e^(9b^2)", r)
        self.assertIn("RANK1_POINT|beta=23/125|check=alpha_R_bound<1|alpha_R_bound~0.9955|verdict=MEASURED_PASS", r)
        self.assertIn("RANK1_POINT|beta=37/200|check=alpha_R_bound<1|alpha_R_bound~1.0112|verdict=MEASURED_FAIL", r)
        self.assertIn("finite_board_ranks_2_to_40=OPEN|Clay_mass_gap=OPEN|float_used=0|json=0", r)


if __name__ == "__main__":
    unittest.main()
