"""Wilson frame V1: replay, frozen predictions W1-W7, and tamper controls.

Predictions were frozen at ca966f4 (docs/WILSON-FRAME-V1-PREDICTION.hbp) before
wilson_frame_exact.py or this test existed; they are prospective.
"""
import hashlib
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import wilson_frame_exact as wf  # noqa: E402

RECEIPT = ROOT / "docs" / "WILSON-FRAME-V1-RECEIPT.hbp"
PREDICTION = ROOT / "docs" / "WILSON-FRAME-V1-PREDICTION.hbp"


def run(script, optimize=False):
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + [str(script)]
    return subprocess.run(cmd, capture_output=True, text=True, timeout=600)


def fields(line):
    return dict(part.split("=", 1) for part in line.split("|")[1:] if "=" in part)


class WilsonFrameTests(unittest.TestCase):
    def test_replay_matches_receipt(self):
        normal = run(ROOT / "wilson_frame_exact.py")
        self.assertEqual(normal.returncode, 0, normal.stderr)
        self.assertEqual(normal.stdout, RECEIPT.read_text())
        self.assertEqual(run(ROOT / "wilson_frame_exact.py", optimize=True).stdout, normal.stdout)
        self.assertIn("PROSPECTIVE", PREDICTION.read_text())

    def test_W1_W2_positive_decreasing_frame(self):
        lines = [fields(x) for x in RECEIPT.read_text().splitlines() if x.startswith("FRAME|")]
        self.assertEqual([x["beta"] for x in lines],
                         ["1/1000", "1/100", "1/18", "1/10", "11/100", "1/5", "13/40", "1/3", "17/50"])
        for x in lines:
            self.assertEqual(x["order"], "1>k1>k2>k3>k4>0")
            self.assertEqual(x["kappa1_lt_beta_over_4"], "YES")
            n, d = (int(v) for v in x["beta"].split("/"))
            # independent check of kappa1 < beta/4 from the printed ceiling
            self.assertLess(int(x["kappa1_ceil_1e15"]) * 4 * d, n * wf.SCALE + 4 * d)

    def test_W3_W4_W5_torus_window(self):
        rows = {fields(x)["beta"]: x for x in RECEIPT.read_text().splitlines() if x.startswith("TORUS2|")}
        for beta in ("1/1000", "1/100", "1/18", "1/10", "11/100"):
            self.assertIn("rank0_9beta=CONSISTENT", rows[beta])
        for beta in ("1/1000", "1/100"):
            self.assertIn("vol06_18beta=CONSISTENT", rows[beta])
        self.assertIn("exact_upper_lt_9beta/100=YES", rows["1/10"])
        for beta in ("1/1000", "1/100", "1/18", "1/10", "11/100", "1/5"):
            self.assertIn("upper_below_1=YES", rows[beta])
        for beta in ("13/40", "1/3", "17/50"):
            self.assertIn("upper_below_1=NO", rows[beta])
        self.assertIn("TORUS2_GEOMETRY|spatial_links=24|distinct_endpoints=24|winding_loops=12", RECEIPT.read_text())

    def test_window_brackets_kappa1_squared(self):
        # the exact window must contain kappa1^2 itself at every coupling
        for p, d in wf.GRID:
            beta = wf.q(p, d)
            k1 = wf.kappa(beta, 1)
            lo = wf.div(wf.mul(k1[0], k1[0]), wf.exp_interval(wf.mul(beta, (48, 1)))[1])
            hi = wf.mul(wf.exp_interval(wf.mul(beta, (24, 1)))[1], wf.mul(k1[1], k1[1]))
            self.assertTrue(wf.lt(lo, wf.mul(k1[0], k1[0])) and wf.lt(wf.mul(k1[1], k1[1]), hi))

    def test_W6_W7_contrast_and_symmetry(self):
        text = RECEIPT.read_text()
        self.assertIn("permutation_frame_quadratic_witness=-1|permutation_frame_positive=REJECT", text)
        self.assertIn("AXIS_SYMMETRY|torus=2^4|signed_permutations=384|plaquettes=96|invariant=YES", text)
        self.assertIn("AXIS_SYMMETRY|torus=4^4|signed_permutations=384|plaquettes=1536|invariant=YES", text)

    def test_independent_series_against_bessel_recurrence(self):
        # I_(r-1) - I_(r+1) = (2r/beta) I_r  =>  kappa_(r-2) - kappa_r = (2r/beta) kappa_(r-1) for r >= 2,
        # with kappa_0 = 1. Check that the enclosures are compatible at r = 2.
        for p, d in wf.GRID:
            beta = wf.q(p, d)
            k1, k2 = wf.kappa(beta, 1), wf.kappa(beta, 2)
            factor = wf.q(4 * d, p)                       # 2r/beta with r = 2
            lhs_lo, lhs_hi = wf.sub((1, 1), k2[1]), wf.sub((1, 1), k2[0])
            rhs_lo, rhs_hi = wf.mul(factor, k1[0]), wf.mul(factor, k1[1])
            self.assertFalse(wf.lt(lhs_hi, rhs_lo) or wf.lt(rhs_hi, lhs_lo), "%d/%d" % (p, d))

    def test_tamper_controls(self):
        source = (ROOT / "wilson_frame_exact.py").read_text()
        cases = (
            # a far too strong claim (beta/10^6 in place of 9 beta) is contradicted by the exact lower edge
            ("need(lt(ratio_lo, mul(beta, (9, 1))), \"rank 0 contradicted at %d/%d\" % (p, d))",
             "need(lt(ratio_lo, mul(beta, (1, 1000000))), \"rank 0 contradicted at %d/%d\" % (p, d))",
             "ValueError: rank 0 contradicted at 1/1000"),
            # dropping a plaquette orientation fix breaks the symmetry check
            ("        y = shift(y, nu, -1, L)\n", "        pass\n", "ValueError: plaquette set not invariant"),
            # a wrong Bessel index (I_(r-1) in place of I_(r+1)) breaks kappa1 < beta/4
            ("    jr = bessel_j(beta, r + 1)\n", "    jr = bessel_j(beta, r - 1)\n", "ValueError: kappa1 < beta/4 at 1/1000"),
        )
        with tempfile.TemporaryDirectory() as tmp:
            for old, new, reason in cases:
                with self.subTest(reason=reason):
                    self.assertEqual(source.count(old), 1, old)
                    bad = pathlib.Path(tmp) / "wilson_frame_exact.py"
                    bad.write_text(source.replace(old, new))
                    out = run(bad)
                    self.assertNotEqual(out.returncode, 0)
                    self.assertEqual(out.stderr.strip().splitlines()[-1], reason)


def sha(path):
    return hashlib.sha256(pathlib.Path(path).read_bytes()).hexdigest()


if __name__ == "__main__":
    unittest.main()
