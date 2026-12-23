"""Review 82: replay, frozen targets, an exact model for the doubling step, and controls.

HOMOGENEOUS SU(2) Wilson action in four dimensions, 0 < beta <= 1/2, periodic cubic slices of even side >= 4: PROOF
CANDIDATE. Targets were frozen in docs/REVIEW82-REPLAY-TARGETS.md before any program was imported. The Z2 check
(target P4) is independent of the imported programs. The checked homogeneous endpoint stays at beta <= 17/50.
"""
import hashlib
import pathlib
import subprocess
import sys
import tempfile
import unittest
from itertools import product

ROOT = pathlib.Path(__file__).resolve().parent.parent
BOX = ROOT / "review82"
TARGETS = ROOT / "docs" / "REVIEW82-REPLAY-TARGETS.md"
PINS = {
    "half82.py": "7b4750f1a0ef2ac806312c983690e0b820a1fec305c5a65d09fa6466059def2b",
    "recon82.py": "5da1b3a7f1ec7af6287f9c2363c9f0b6502dfaf15b45b65b02ab9ccae49dc8b6",
    "half82.hbp": "0735c531e5cfb85314ac049589afbb6c0927c2b3d6c49ae3bc2c72076c360ddb",
    "recon82.hbp": "ed30187e8ffe914d7a57956e96fb673b71e7f18715f6e47f8708424a91e2b1c2",
}
GIGA = 1000000000


def run(script, optimize=False):
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + [str(script)]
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


class Review82Tests(unittest.TestCase):
    def test_bytes_targets_and_classification(self):
        text = TARGETS.read_text()
        self.assertIn("Post-exploration replication, not a prospective prediction", text)
        self.assertIn("Class: **PROOF CANDIDATE**", text)
        self.assertIn("stays at **β ≤ 17/50**", text)
        for name, digest in PINS.items():
            self.assertEqual(hashlib.sha256((BOX / name).read_bytes()).hexdigest(), digest, name)
            self.assertIn(digest, text, name)

    def test_replay_normal_and_optimized(self):
        for stem in ("half82", "recon82"):
            for optimize in (False, True):
                with self.subTest(program=stem, optimize=optimize):
                    out = run(BOX / (stem + ".py"), optimize)
                    self.assertEqual(out.returncode, 0, out.stderr.decode())
                    self.assertEqual(out.stdout, (BOX / (stem + ".hbp")).read_bytes())

    def test_P1_P2_P3_values(self):
        lines = (BOX / "half82.hbp").read_text().splitlines()
        cells = [x.split("|") for x in lines if x.startswith("CELL|")]
        ends = [[int(v.split("/")[0]) for v in c[1][len("beta=["):-1].split(",")] for c in cells]
        self.assertEqual(len(cells), 23)
        self.assertEqual((ends[0][0], ends[-1][1]), (0, 400))
        self.assertTrue(all(a[1] == b[0] for a, b in zip(ends, ends[1:])))
        largest = max(int(c[6].split("<=")[1]) for c in cells)
        self.assertEqual(largest, 36500761)
        # 1 + x + x^2/2 at x = 359/10000 is a lower bound of exp(x)
        self.assertLessEqual(largest * 200000000, GIGA * (2 * 359 * 10000 + 359 * 359))
        self.assertIn("single_steps_to_n=63", lines[-2])
        self.assertIn("lambda1/lambda0<=835/1000 on every cubic slice of side 2n, n>=2", lines[-2])
        other = (BOX / "recon82.hbp").read_text()
        for piece in ("E2_one_charge=12|E4_neutral=54|", "odd_energies=0", "count=30|cover=(0,1/2]|",
                      "largest_exp(e2)-1_1e9<=36370006"):
            self.assertIn(piece, other)

    def test_P4_doubling_in_an_exact_model(self):
        checked = without_flux = 0
        for p, q in ((1, 5), (1, 2), (4, 5)):
            table = {}
            for sides in ((2, 2, 2), (2, 2, 4), (2, 4, 2), (2, 4, 4)):
                table[sides] = {f: surfaces(sides, f, p, q) for f in product((0, 1), repeat=3)}
            for small, d, big in (((2, 2, 2), 2, (2, 2, 4)), ((2, 2, 2), 1, (2, 4, 2)),
                                  ((2, 2, 4), 1, (2, 4, 4)), ((2, 4, 2), 2, (2, 4, 4))):
                keep = [k for k in range(3) if k != d]
                for e in product((0, 1), repeat=2):
                    def flux(b):
                        f = [b] * 3
                        for k, v in zip(keep, e):
                            f[k] = v
                        return tuple(f)
                    u, n = [table[small][flux(b)] for b in (0, 1)], [table[big][flux(b)] for b in (0, 1)]
                    # both sides carry the same power of q
                    self.assertLessEqual(n[0], u[0] * u[0] + u[1] * u[1])
                    self.assertLessEqual(n[0] + n[1], (u[0] + u[1]) * (u[0] + u[1]))
                    checked += 2
                    without_flux += n[0] > u[0] * u[0]
        self.assertEqual(checked, 96)
        self.assertGreater(without_flux, 0)

    def test_N1_negative_controls(self):
        cases = (
            ("half82.py", (("E2 = 359 ", "E2 = 350 "),), "ArithmeticError: cell"),
            ("half82.py", (("range(366, 400, 2)", "range(366, 424, 2)"), ("CELLS[-1][1] == 400", "CELLS[-1][1] == 424")),
             "ArithmeticError: cell"),
            ("half82.py", (("seed(), 2, 835, 1000", "seed(), 2, 800, 1000"),), "ArithmeticError: rate at n = 211"),
            ("half82.py", ((", (350, 366)]", ", (351, 366)]"),), "ArithmeticError: cover"),
            ("recon82.py", (("(4, 0): 54", "(4, 0): 53"),), "ArithmeticError: states"),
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
