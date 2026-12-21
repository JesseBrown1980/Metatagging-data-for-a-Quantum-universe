"""Independent and adversarial checks for the heat-bath R1 certificate."""
import pathlib
import unittest

import strong_end_heat_bath_r1_exact as H
from strong_end_dobrushin_exact import rat, rcmp, rmul


class StrongEndHeatBathR1Tests(unittest.TestCase):
    def test_frozen_rational_cap(self):
        self.assertEqual(H.a_squared(rat(31, 100)), rat(826795254021414976, 828883792299466875))

    def test_J_increasing_and_F_range_on_a_grid(self):
        for t in (rat(0), rat(1, 30), rat(1, 10)):
            prev = None
            for i in range(0, 501, 5):
                B = rat(i, 100)
                f = H.F_of(B, t)
                self.assertTrue(rcmp(rat(1, 5), f) < 0 and rcmp(f, rat(3, 10)) < 0)
                j = H.J_of(B, t)
                if prev is not None:
                    self.assertTrue(rcmp(prev, j) <= 0)
                prev = j
            self.assertTrue(rcmp(H.J_of(rat(5), t), H.radd(rat(25, 4), rmul(rat(-7, 2), t))) <= 0)

    def test_wrong_deficit_factor_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "d = 6/7"):
            H.constants(d=rat(9, 10))

    def test_symbolic_identities_and_ode(self):
        self.assertEqual(H.symbolic_identities(), 5)
        self.assertEqual(H.z2_ode(30), 30)
        self.assertEqual(H.curvature_bound()[1], rat(1, 768))

    def test_controls(self):
        self.assertTrue(rcmp(H.a_squared(rat(79, 250), upper=False), rat(1)) > 0)
        with self.assertRaises(ValueError):
            H.a_squared(rat(32, 100))
        self.assertTrue(rcmp(H.exp_upper(rat(93, 25)), rat(42)) < 0)
        self.assertTrue(rcmp(H.exp_upper(rat(4)), rat(42)) > 0)   # e^4 > 42: the bound is not vacuous

    def test_receipt_matches_committed_file(self):
        want = pathlib.Path(__file__).resolve().parent.parent / "docs" / "STRONG-END-HEAT-BATH-R1-RECEIPT.hbp"
        self.assertEqual("\n".join(H.exact_receipt()) + "\n", want.read_text())


if __name__ == "__main__":
    unittest.main()
