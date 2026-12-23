"""Review 85: replay, frozen targets, exact models for the three new steps, and controls.

HOMOGENEOUS SU(2) Wilson action in four dimensions, 1/2 <= beta <= 57/100, periodic cubic slices of even side >= 4: PROOF
CANDIDATE. Targets were frozen in docs/REVIEW85-REPLAY-TARGETS.md before any program was imported. The Z2 checks
(targets P4 to P6) are independent of the imported programs. The checked homogeneous endpoint stays at beta <= 17/50.
"""
import hashlib
import pathlib
import subprocess
import sys
import tempfile
import unittest
from itertools import product

ROOT = pathlib.Path(__file__).resolve().parent.parent
BOX = ROOT / "review85"
BASE = ROOT / "review82"
TARGETS = ROOT / "docs" / "REVIEW85-REPLAY-TARGETS.md"
PINS = {
    BOX / "reach85.py": "1d9506765b86c583d94a24a1784a09e0c746d08158325ef326ebc6bc5b04448d",
    BOX / "recon85.py": "9c398b7582f79a9891e86d7e28178c17e39e094debce50e4ab65bc00e3d1ce01",
    BOX / "reach85.hbp": "253cfc954c517fb1b9fe4dfb18dd7f3c2da0c59212cce97f113b2f1fa7acbec8",
    BOX / "recon85.hbp": "c413f6514ab84c960500cf9332add5318155908b455007e6ce8387fcc70aee00",
    BASE / "half82.py": "7b4750f1a0ef2ac806312c983690e0b820a1fec305c5a65d09fa6466059def2b",
    BASE / "recon82.py": "5da1b3a7f1ec7af6287f9c2363c9f0b6502dfaf15b45b65b02ab9ccae49dc8b6",
}
GIGA = 1000000000
LAUNCH = "import runpy, sys; sys.path[:0] = [sys.argv[2]]; runpy.run_path(sys.argv[1], run_name='__main__')"


def run(script, optimize=False):
    """the programs import half82 or recon82 from review82/"""
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + ["-c", LAUNCH, str(script), str(BASE)]
    return subprocess.run(cmd, capture_output=True, timeout=900)


def surfaces(sides, flux, p, q):
    """3D Z2 gauge theory: sum over closed surfaces of the class `flux` of p^area q^(3V-area), through domain walls of
    Ising spins that are antiperiodic along k where flux[k] = 1. Exact integers."""
    a, b, t = sides
    n = a * b
    size = 1 << n

    def spin(s, x, y):
        return s >> ((x % a) * b + y % b) & 1

    layer = []
    for s in range(size):
        k = 0
        for x in range(a):
            for y in range(b):
                k += spin(s, x, y) ^ spin(s, x + 1, y) ^ (flux[0] and x == a - 1)
                k += spin(s, x, y) ^ spin(s, x, y + 1) ^ (flux[1] and y == b - 1)
        layer.append(pow(p, k) * pow(q, 2 * n - k))
    total = 0
    for start in range(size):
        row = [0] * size
        row[start] = 1
        for step in range(t):
            row = [d * v for d, v in zip(layer, row)]
            same, other = (p, q) if flux[2] and step == t - 1 else (q, p)
            for bit in range(n):
                m = 1 << bit
                row = [same * row[i] + other * row[i ^ m] for i in range(size)]
        total += row[start]
    assert total % 2 == 0
    return total // 2


def two_layers(a, b, p, q):
    """the same model on two layers of an a x b torus with free ends: weights (even, odd) of the flux through the layers,
    p^area q^(4ab-area). A closed surface is a set A of plaquettes in one layer, A or its complement in the other, and the
    vertical plaquettes over the boundary of A."""
    n = a * b
    even = odd = 0
    for s in range(1 << n):
        def spin(x, y):
            return s >> ((x % a) * b + y % b) & 1
        size = bin(s).count("1")
        edge = sum((spin(x, y) ^ spin(x + 1, y)) + (spin(x, y) ^ spin(x, y + 1)) for x in range(a) for y in range(b))
        even += pow(p, 2 * size + edge) * pow(q, 4 * n - 2 * size - edge)
        odd += pow(p, n + edge) * pow(q, 3 * n - edge)
    return even, odd


class Review85Tests(unittest.TestCase):
    def test_bytes_targets_and_classification(self):
        text = TARGETS.read_text()
        self.assertIn("Post-exploration replication, not a prospective prediction", text)
        self.assertIn("Class: **PROOF CANDIDATE**", text)
        self.assertIn("stays at **β ≤ 17/50**", text)
        for path, digest in PINS.items():
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), digest, path.name)
            self.assertIn(digest, text, path.name)

    def test_replay_normal_and_optimized(self):
        for stem in ("reach85", "recon85"):
            for optimize in (False, True):
                with self.subTest(program=stem, optimize=optimize):
                    out = run(BOX / (stem + ".py"), optimize)
                    self.assertEqual(out.returncode, 0, out.stderr.decode())
                    self.assertEqual(out.stdout, (BOX / (stem + ".hbp")).read_bytes())

    def test_P1_P2_P3_values(self):
        lines = (BOX / "reach85.hbp").read_text().splitlines()
        cells = [x.split("|") for x in lines if x.startswith("CELL|")]
        ends = [[int(v.split("/")[0]) for v in c[1][len("beta=["):-1].split(",")] for c in cells]
        values = [int(c[8].split("<=")[1]) for c in cells]
        self.assertEqual(len(cells), 18)
        self.assertEqual((ends[0][0], ends[-1][1]), (800, 912))
        self.assertEqual((800 * 2, 896 * 25, 912 * 100), (1600, 1600 * 14, 1600 * 57))
        self.assertTrue(all(a[1] == b[0] for a, b in zip(ends, ends[1:])))
        for number, low, high, largest in ((359, 800, 896, 34358), (408, 896, 912, 41584)):
            part = [v for v, e in zip(values, ends) if low <= e[0] and e[1] <= high]
            self.assertEqual(max(part), largest)
            # 1 + x + x^2/2 at x = number/10000 is a lower bound of exp(x)
            self.assertLessEqual(largest * 200000000, 1000000 * (2 * number * 10000 + number * number))
        gaps = [x for x in lines if x.startswith("GAP|")]
        self.assertEqual(len(gaps), 2)
        self.assertIn("e(2)<=359/10000|lambda1/lambda0<=835/1000 on every cubic slice of side 2n, n>=2|single_steps_to_n=63", gaps[0])
        self.assertIn("e(2)<=408/10000|lambda1/lambda0<=91/100 on every cubic slice of side 2n, n>=2|single_steps_to_n=124", gaps[1])
        other = (BOX / "recon85.hbp").read_text()
        for piece in ("slice=2x2|0:10/84,1:4/16,2:12/80|", "slice=2x2x2|0:54/492,1:16/64,2:32/288,3:0/0",
                      "cover=[1000/2000,1120/2000]|largest_exp(e2)-1_1e9<=34484397|", "rate=835/1000,n=63|PASS",
                      "cover=[1120/2000,1140/2000]|largest_exp(e2)-1_1e9<=41434071|", "rate=91/100,n=124|PASS"):
            self.assertIn(piece, other)

    def test_P4_P5_P6_exact_model(self):
        for p, q in ((1, 5), (1, 2), (4, 5)):
            torus = {s: {f: surfaces(s, f, p, q) for f in product((0, 1), repeat=3)} for s in ((2, 2, 2), (2, 2, 4), (2, 4, 4))}
            with self.subTest(target="P4 lower half: Z(4 steps) >= (Z(2 free layers)/Z(slice))^4", p=p, q=q):
                for a, b in ((2, 2), (2, 4)):
                    flat = pow(p, a * b) + pow(q, a * b)
                    self.assertGreaterEqual(sum(torus[a, b, 4].values()) * pow(flat, 4), pow(sum(two_layers(a, b, p, q)), 4))
            with self.subTest(target="P5 slab: fourth powers of its two flux weights", p=p, q=q):
                small, large = two_layers(2, 2, p, q), sum(two_layers(4, 4, p, q))
                self.assertLessEqual(large, pow(small[0], 4) + pow(small[1], 4))
            with self.subTest(target="P6 flux-free weights and the doubling step that uses them", p=p, q=q):
                free = (0, 0, 0)
                self.assertGreaterEqual(torus[2, 2, 2][free] * pow(q, 6), pow(q, 24) * (pow(q, 6) + 8 * pow(p, 6)))
                den = pow(q, 6) * (pow(q, 4) + pow(p, 4))
                num = den + 4 * pow(p, 6) * pow(q, 4)
                self.assertGreaterEqual(torus[2, 2, 4][free] * pow(den, 4), pow(q, 48) * pow(num, 4))
                u0, u1 = torus[2, 2, 2][free], torus[2, 2, 2][0, 0, 1]
                self.assertLessEqual(torus[2, 2, 4][0, 0, 1] * pow(den, 4), (u0 + u1) * (u0 + u1) * pow(den, 4) - pow(q, 48) * pow(num, 4))
                if 2 * p <= q:  # control: subtracting the square of the improved weight is too much at weak activity
                    self.assertGreater(torus[2, 2, 4][0, 0, 1] * pow(den, 8), (u0 + u1) * (u0 + u1) * pow(den, 8) - pow(q, 48) * pow(num, 8))

    def test_N1_negative_controls(self):
        cases = (
            ("reach85.py", (("(408, 91, 100,", "(407, 91, 100,"),), "ArithmeticError: cell"),
            ("reach85.py", (("range(907, 912)", "range(907, 913)"), ("== 912", "== 913")), "ArithmeticError: cell"),
            ("reach85.py", (("(408, 91, 100,", "(408, 87, 100,"),), "ArithmeticError: rate at n = 99"),
            ("reach85.py", (("(862, 872), ", ""),), "ArithmeticError: cover inside"),
            ("reach85.py", (("+6*lo_mul(lo_pw(lo.u, 4), lo_c1, lo_c1)", ""),), "ArithmeticError: cell"),
            ("reach85.py", (("return one, two", "return S, S"),), "ArithmeticError: cell"),
            ("reach85.py", (("[25, 110, 121,", "[25, 100, 121,"),), "ArithmeticError: factor 11/5"),
            ("recon85.py", (("== {2} else 16", "== {2} else 15"),), "ArithmeticError: neutral states, 2x2"),
        )
        for name, changes, reason in cases:
            with self.subTest(changes=changes), tempfile.TemporaryDirectory() as tmp:
                source = (BOX / name).read_text()
                for old, new in changes:
                    self.assertEqual(source.count(old), 1, old)
                    source = source.replace(old, new)
                path = pathlib.Path(tmp) / name
                path.write_text(source)
                out = run(path, True)
                self.assertNotEqual(out.returncode, 0)
                self.assertEqual(out.stderr.decode().strip().splitlines()[-1], reason)


if __name__ == "__main__":
    unittest.main()
