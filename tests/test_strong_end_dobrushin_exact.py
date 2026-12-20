"""Independent exact and adversarial checks for the strong-end Dobrushin certificate."""
import unittest
from itertools import product
from math import factorial

from strong_end_dobrushin_exact import (
    NEIGHBOURS, activity, bessel_coeff, bessel_interval, character_cutoff,
    crude_alpha_bound, dobrushin_alpha_bound, dobrushin_verdict, exact_receipt,
    lemma_A, lemma_B, lemma_B_series, link_neighbourhood, plaquette_links, rat,
    rcmp, show, SCALE,
)


class StrongEndDobrushinTests(unittest.TestCase):
    def test_geometry_by_independent_count(self):
        # every plaquette of Z^4 through a link: 3 transverse axes x 2 sides
        e = ((0, 0, 0, 0), 0)
        count = 0
        others = set()
        for x in product((-1, 0, 1), repeat=4):
            for mu, nu in ((a, b) for a in range(4) for b in range(a + 1, 4)):
                pl = plaquette_links(x, mu, nu)
                if e in pl:
                    count += 1
                    others.update(f for f in pl if f != e)
        self.assertEqual(count, 6)
        self.assertEqual(len(others), 18)
        self.assertEqual(link_neighbourhood(), (6, 18, 1, 1))
        self.assertEqual(NEIGHBOURS, 18)

    def test_lemma_A_all_orders_closed_form(self):
        orders, negative = lemma_A(200)
        self.assertEqual((orders, negative), (200, 0))
        # the k = 0 coefficient vanishes: E[t^2] = 1/4 exactly at x = 0
        c0 = rat(1, 2 * factorial(0) * factorial(2))
        self.assertEqual(rcmp(c0, rat(1, 4)), 0)

    def test_lemma_B_coefficients_and_tail(self):
        b = lemma_B(122)
        self.assertEqual(b["d2"], (0, 1))
        self.assertEqual(b["d4"], (1, 8))
        self.assertEqual(b["d6"], (7, 96))
        self.assertEqual(b["negative"], 0)
        self.assertEqual(b["odd_nonzero"], 0)
        self.assertTrue(b["tail_below_d4"])

    def test_lemma_B_d4_independently(self):
        # d4 = (1/4) c1_0 c1_1 * 2 - (1/2)(c2_0 c1_1 + c2_1 c1_0) - c1_0 c3_0 + c2_0^2
        c = bessel_coeff
        terms = [
            (rat(1, 4), 2, c(1, 0), c(1, 1)),
            (rat(-1, 2), 1, c(2, 0), c(1, 1)),
            (rat(-1, 2), 1, c(2, 1), c(1, 0)),
            (rat(-1), 1, c(1, 0), c(3, 0)),
            (rat(1), 1, c(2, 0), c(2, 0)),
        ]
        num, den = 0, 1
        for f, mult, a, b in terms:
            t = (f[0] * mult * a[0] * b[0], f[1] * a[1] * b[1])
            num, den = num * t[1] + t[0] * den, den * t[1]
        self.assertEqual(rat(num, den), (1, 8))

    def test_tail_control_rejects_too_short_series(self):
        # with only 8 orders the crude tail bound is not below d4: the lemma does not certify
        self.assertFalse(lemma_B(8)["tail_below_d4"])

    def test_dobrushin_bound_and_three_valued_verdicts(self):
        self.assertEqual(dobrushin_alpha_bound(rat(1, 18)), (1, 2))
        self.assertEqual(dobrushin_verdict(rat(1, 10)), ("MEASURED_PASS", (9, 10)))
        self.assertEqual(dobrushin_verdict(rat(1, 9)), ("MEASURED_FAIL", (1, 1)))
        self.assertEqual(dobrushin_verdict(rat(1, 3))[0], "MEASURED_FAIL")
        self.assertEqual(dobrushin_verdict(rat(1, 2)), ("NOT_MEASURED|reason=BUDGET", None))
        # strictly below 1 exactly when beta < 1/9
        for n in range(1, 60):
            beta = rat(n, 540)
            v, a = dobrushin_verdict(beta)
            self.assertEqual(v == "MEASURED_PASS", 9 * n < 540)
            self.assertEqual(a, rat(9 * n, 540))

    def test_calibration_is_the_classical_threshold(self):
        self.assertEqual(crude_alpha_bound(rat(1, 18)), (1, 1))
        self.assertEqual(rcmp(dobrushin_alpha_bound(rat(1, 18)), crude_alpha_bound(rat(1, 18))), -1)

    def test_activity_and_bessel_enclosures(self):
        u18, u9 = activity(1, 18), activity(1, 9)
        self.assertEqual(show(u18), "[0.013887,0.013888]")
        self.assertEqual(show(u9), "[0.027763,0.027764]")
        lo, hi = bessel_interval(1, 1, 9)
        self.assertLess(lo, hi)
        # I_1(x) > x/2 for x > 0: an independent lower check at x = 1/9
        self.assertGreater(lo * 18, SCALE)

    def test_character_cutoffs(self):
        self.assertEqual(character_cutoff(1, 18), 9)
        self.assertEqual(character_cutoff(1, 8), 11)

    def test_receipt_frozen_rows(self):
        r = exact_receipt()
        self.assertIn("alpha<=9*beta|valid_beta=[0,1/3]|strict_alpha<1_for=beta<1/9", r)
        self.assertIn("DOBRUSHIN_POINT|beta=1/9|check=alpha_bound<1|alpha_bound=1|verdict=MEASURED_FAIL", r)
        self.assertIn("finite_board_ranks_1_to_40=OPEN|Clay_mass_gap=OPEN|float_used=0|json=0", r)

    def test_series_length_guard(self):
        with self.assertRaisesRegex(ValueError, "bad_order"):
            lemma_B(7)
        self.assertEqual(len([p for p in lemma_B_series(20) if p % 2 == 0]), 10)


if __name__ == "__main__":
    unittest.main()
