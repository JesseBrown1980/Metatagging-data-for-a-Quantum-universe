"""Replay and adversarial checks for the Review 69 follow-up checkers.

ym4_followup69.py, ym4_projection_lift.py and check69.py are kept byte for
byte as forwarded. Targets were frozen at 5e22279 in
docs/STRONG-END-REVIEW69-REPLAY-TARGETS.md before any of them was imported.
"""
import hashlib
import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
TARGETS = DOCS / "STRONG-END-REVIEW69-REPLAY-TARGETS.md"
FOLLOWUP = DOCS / "STRONG-END-REVIEW69-FOLLOWUP.hbp"
WEIGHTS = DOCS / "STRONG-END-REVIEW69-FOLLOWUP-WEIGHTS.hbp"
LIFT = DOCS / "STRONG-END-REVIEW69-PROJECTION-LIFT.hbp"

PINS = {
    "ym4_followup69.py": "10cea6828d6982ffde62ae735d33d1efea51c2ce7cc6305ee153e00f25145bd6",
    "ym4_projection_lift.py": "f31d5e2a9734c01479241e8ddec8a28b8dbcafc200259e28364472eeac68454d",
    "check69.py": "a4af94765c0510aff6808f99eb8d07c5af6cb0b41ec8c26bd3ec0745cd75d35a",
    "ym4_rank2.py": "8d493539b858d43a3a55765fd1e81943629e8304c16ffdde114391a8caaf127a",
}
RECEIPTS = {
    FOLLOWUP: "3bbbfd1bec3110868c685027f6ad97c7bcad36309b4caf073b824b12e5d791ea",
    WEIGHTS: "20b7c5838a7fa29ae30f503125f8fb140fc547078ac1a7fd6702196cb0e885b4",
    LIFT: "f34b37dbbab5083833063835acffe92c485c206afa3d8d3f8f5c4123e7f215de",
}
R2_Q = "209615401896832063715997/210254477561000000000000"


def sha(path):
    return hashlib.sha256(pathlib.Path(path).read_bytes()).hexdigest()


def run(script, *args, cwd=None, optimize=False):
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + [str(script)] + list(args)
    return subprocess.run(cmd, capture_output=True, text=True, timeout=900, cwd=cwd)


def fields(line):
    return dict(part.split("=", 1) for part in line.split("|")[1:] if "=" in part)


def frac(text):
    n, d = text.split("/")
    return int(n), int(d)


def below(text, n, d=1):
    a, b = frac(text)
    return a * d < n * b


def lines(path, tag, contains=""):
    return [x for x in path.read_text().splitlines() if x.startswith(tag + "|") and contains in x]


def one(path, tag, contains=""):
    found = lines(path, tag, contains)
    assert len(found) == 1, (tag, contains, found)
    return fields(found[0])


class Review69Tests(unittest.TestCase):
    def test_bytes_and_receipts(self):
        targets = TARGETS.read_text()
        self.assertIn("Post-exploration replication, not a prospective prediction", targets)
        for name, digest in PINS.items():
            self.assertEqual(sha(ROOT / name), digest, name)
            self.assertIn(digest, targets)
        for path, digest in RECEIPTS.items():
            self.assertEqual(sha(path), digest, path.name)

    def test_check69_replay_cross_check_and_controls(self):
        # T1 and T12: check69.py replays all three outputs in both modes against
        # the receipts, recomputes the 182 rows and runs its six mutations.
        with tempfile.TemporaryDirectory() as tmp:
            tmp = pathlib.Path(tmp)
            for name in PINS:
                shutil.copy2(ROOT / name, tmp / name)
            shutil.copy2(LIFT, tmp / "YM4-projection-lift.hbp")
            shutil.copy2(FOLLOWUP, tmp / "YM4-followup69.hbp")
            shutil.copy2(WEIGHTS, tmp / "YM4-followup69-weights.hbp")
            out = run(tmp / "check69.py", cwd=tmp)
            self.assertEqual(out.returncode, 0, out.stderr)
            got = out.stdout.splitlines()
            self.assertEqual(got[-1], "PASS|replay=ordinary_and_optimized|analysis=WRITTEN")
            self.assertIn("CONTROLS|six_mutations_rejected=YES", got)
            peaks = [fields(x)["peak"] for x in got if x.startswith("CROSS_CHECK|")]
            local = [fields(x)["hi"] for x in lines(FOLLOWUP, "MATRIX", "|local=1|")]
            self.assertEqual(peaks, local)

    def test_base_replays(self):
        # T2: both checkers verify the imported rank-2 checker beside them.
        out = run(ROOT / "ym4_followup69.py", "--base")
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertTrue(out.stdout.startswith("BASE|verified=checker_and_both_modes|ordinary_and_optimized=YES\n"))
        self.assertEqual(out.stdout.split("\n", 1)[1], FOLLOWUP.read_text())
        out = run(ROOT / "ym4_projection_lift.py", "--base")
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertEqual(out.stdout, "BASE|checker_and_weights=PASS\n" + LIFT.read_text())

    def test_frozen_targets_from_receipts(self):
        # T3 census
        self.assertEqual(lines(FOLLOWUP, "OVERLAP")[0],
                         "OVERLAP|rows=11648|row_max=19602|scale=10000|"
                         "loads_each_128=394911,426984,440908,481584,513903")
        # T4 packing and cuts
        self.assertEqual(one(FOLLOWUP, "PACK")["subsets_size_0_to_4"], "1,170,1366,614,5")
        self.assertEqual([fields(x)["leading_pairs"] for x in lines(FOLLOWUP, "CUT")],
                         ["586", "585", "584", "586", "585"])
        # T5 at 13/40
        self.assertEqual(one(FOLLOWUP, "VARIANCE", "beta=13/40|input_q=" + R2_Q)["ceiling"], "803")
        m = one(FOLLOWUP, "MATRIX", "beta=13/40|local=1|")
        self.assertTrue(below(m["hi"], 992, 1000))
        self.assertEqual(m["hi_ceil_1e9"], "991023850")
        # T6 at 163/500
        u = one(FOLLOWUP, "MATRIX", "beta=163/500|local=0|")
        a, b = frac(u["lo"])
        self.assertTrue(a > b)
        m = one(FOLLOWUP, "MATRIX", "beta=163/500|local=1|")
        self.assertTrue(below(m["hi"], 999, 1000))
        self.assertEqual(m["hi_ceil_1e9"], "998186767")
        self.assertTrue(below(m["cost_cap"], 511, 500))
        # T7 feedback
        for beta in ("13/40", "163/500"):
            ceil = one(FOLLOWUP, "THIRD", "beta=%s|local=1|" % beta)["high_ceil_1e9"].split(",")
            self.assertEqual(len(ceil), 5)
            self.assertTrue(all(int(c) < 10**9 for c in ceil))
        ceil = one(FOLLOWUP, "THIRD", "beta=163/500|local=0|")["high_ceil_1e9"].split(",")
        self.assertTrue(all(int(c) > 10**9 for c in ceil))
        # T8 variance lift
        for beta, q, n in (("13/40", R2_Q, 803), ("13/40", m_hi(FOLLOWUP, "13/40"), 274),
                           ("163/500", m_hi(FOLLOWUP, "163/500"), 1351)):
            v = one(FOLLOWUP, "VARIANCE", "beta=%s|input_q=%s|" % (beta, q))
            self.assertTrue(below(v["full"], n))
            if n != 803:
                a, b = frac(v["full"])
                self.assertTrue(a > (n - 1) * b)
        # T10 curvature
        c = one(FOLLOWUP, "CURVATURE")
        self.assertEqual((c["single_link_only"], c["tail_lt"]), ("YES", "1/169"))
        self.assertTrue(lines(FOLLOWUP, "PASS")[0].endswith("physical_transfer_and_continuum=OPEN"))
        # T11 projection lift
        self.assertTrue(below(one(LIFT, "COARSE")["inverse_lt"], 1500))
        loc = one(LIFT, "LOCAL")
        self.assertTrue(below(loc["first_inverse_lt"], 402) and below(loc["full_inverse_lt"], 814))
        pre = one(LIFT, "PRECISE")
        self.assertTrue(below(pre["full_inverse_le"], 803) and not below(pre["full_inverse_le"], 802))
        binary = one(LIFT, "BINARY")
        self.assertEqual((binary["tests"], binary["violations"]), ("32000", "0"))
        self.assertTrue(int(binary["zero_correlation_mutation_fails"]) > 0)

    def test_extra_mutations(self):
        # Beyond check69.py: tighten each published bound, or disable a control.
        cases = [
            ("ym4_followup69.py", "(R(13,40),274)", "(R(13,40),273)", "lift interval"),
            ("ym4_followup69.py", "need(q < (R(992,1000)", "need(q < (R(991,1000)", "row target"),
            ("ym4_followup69.py", "scalars(sq(R(327,1000)))", "scalars(sq(R(326,1000)))",
             "control accepted tilt range"),
            ("ym4_projection_lift.py", "at_most(b2,803)", "at_most(b2,802)", "inverse bound"),
            ("ym4_projection_lift.py", "b1 = lift(b0,(3,200),77)", "b1 = lift(b0,(3,200),200)",
             "inverse bound"),
        ]
        with tempfile.TemporaryDirectory() as tmp:
            tmp = pathlib.Path(tmp)
            shutil.copy2(ROOT / "ym4_rank2.py", tmp / "ym4_rank2.py")
            for name, old, new, reason in cases:
                with self.subTest(name=name, reason=reason):
                    source = (ROOT / name).read_text()
                    self.assertEqual(source.count(old), 1, old)
                    bad = tmp / name
                    bad.write_text(source.replace(old, new))
                    out = run(bad, cwd=tmp)
                    self.assertNotEqual(out.returncode, 0)
                    self.assertEqual(out.stderr.strip().splitlines()[-1], "ValueError: " + reason)


def m_hi(path, beta):
    return one(path, "MATRIX", "beta=%s|local=1|" % beta)["hi"]


if __name__ == "__main__":
    unittest.main()
