"""Independent and adversarial checks for the rank-1 Kantorovich certificate."""
import pathlib
import unittest
from itertools import combinations, product

import strong_end_wasserstein_r1_exact as W
from strong_end_decimation_exact import COVER
from strong_end_dobrushin_exact import rat, rcmp, rmul


class StrongEndWassersteinR1Tests(unittest.TestCase):
    def test_occurrence_counts_from_the_cover_table(self):
        # independent of the module: enumerate plaquettes near the period cell, group by removed link
        def removed(link):
            return COVER[tuple(v % 2 for v in link[0])] == link[1]
        def shift(x, mu):
            return tuple(u + int(j == mu) for j, u in enumerate(x))
        stars = {}
        for x in product(range(-2, 4), repeat=4):
            for m, n in combinations(range(4), 2):
                pl = ((x, m), (shift(x, m), n), (shift(x, n), m), (x, n))
                cut = [e for e in pl if removed(e)]
                self.assertEqual(len(cut), 1)
                stars.setdefault(cut[0], []).append(tuple(e for e in pl if e != cut[0]))
        counted = 0
        for x in product((0, 1), repeat=4):
            for mu in range(4):
                e = (x, mu)
                if removed(e):
                    continue
                near, far, centres = [], [], set()
                for s, triples in stars.items():
                    mine = [t for t in triples if e in t]
                    if not mine:
                        continue
                    self.assertEqual(len(triples), 6)
                    centres.add(s)
                    near += [l for l in mine[0] if l != e]
                    far += [l for t in triples if e not in t for l in t]
                self.assertEqual((len(centres), len(near), len(far)), (6, 12, 90))
                counted += 1
        self.assertEqual(counted, 48)

    def test_square_completion_needs_the_right_constant(self):
        R, Z, D, c = W.R, W.Z, W.D, W.c
        for b in (1, 2):
            good = c(-5 * b) * R * (c(-5) * Z + R * D) + c(b * b + b * (5 - b)) * R * R * D
            bad = c(-5 * b) * R * (c(-5) * Z + R * D) + c(b * b + b * (4 - b)) * R * R * D
            self.assertTrue(good == c(25 * b) * R * Z)
            self.assertFalse(bad == c(25 * b) * R * Z)
        self.assertEqual(W.polynomial_identities(), 8)

    def test_series_and_bounds(self):
        self.assertEqual(W.series_identities(40), 40)
        b = W.deduced_bounds()
        self.assertEqual(b["a_min"], rat(3, 14))
        self.assertEqual(b["slope_min"], rat(131, 20384))
        self.assertTrue(rcmp(b["slope_min"], rat(1, 160)) > 0)
        for n, lo, hi in W.a_spot_checks():
            self.assertTrue(rcmp(lo, rat(3, 14)) >= 0 and rcmp(hi, rat(1, 4)) <= 0)

    def test_tampered_series_coefficient_is_rejected(self):
        saved = W.zc
        try:
            W.zc = lambda m, k: rat(1, 4 ** k * (k + 1)) if k == 3 else saved(m, k)
            with self.assertRaises(ValueError):
                W.series_identities(10)
        finally:
            W.zc = saved

    def test_near_and_far_on_a_grid(self):
        t = rat(1, 9)
        cap_near = W.radd(rat(5, 4), rmul(rat(-299, 576), t))
        best = None
        for i in range(0, 501):
            B = rat(i, 100)
            nb = W.near_bound(B, t)
            self.assertTrue(rcmp(nb, cap_near) <= 0)
            fb = W.far_bracket(B)
            self.assertTrue(rcmp(fb, rat(3169, 1320)) <= 0)
            best = fb if best is None or rcmp(fb, best) > 0 else best
        self.assertEqual(W.near_bound(rat(5), t), cap_near)
        self.assertEqual(W.far_bracket(rat(65, 22)), rat(3169, 1320))

    def test_verdicts_and_monotone_majorant(self):
        self.assertEqual(W.verdict(rat(3, 10))[0], "MEASURED_PASS")
        self.assertEqual(W.verdict(rat(3033, 10000))[0], "MEASURED_PASS")
        self.assertEqual(W.verdict(rat(3034, 10000))[0], "MEASURED_FAIL")
        self.assertTrue(rcmp(W.m_squared(rat(3, 10)), rmul(rat(977887, 1000000), rat(977887, 1000000))) < 0)
        prev = None
        for n in range(1, 334):
            m2 = W.m_squared(rat(n, 1000), upper=False)
            if prev is not None:
                self.assertTrue(rcmp(prev, m2) < 0)
            prev = m2
        # dropping the negative t-correction (loss 0) breaks the certificate at 3033/10000
        self.assertTrue(rcmp(W.m_squared(rat(3033, 10000), loss=rat(0)), rat(1)) > 0)
        with self.assertRaises(ValueError):
            W.m_squared(rat(34, 100))

    def test_receipt_matches_committed_file(self):
        want = pathlib.Path(__file__).resolve().parent.parent / "docs" / "STRONG-END-WASSERSTEIN-R1-RECEIPT.hbp"
        self.assertEqual("\n".join(W.exact_receipt()) + "\n", want.read_text())


if __name__ == "__main__":
    unittest.main()
