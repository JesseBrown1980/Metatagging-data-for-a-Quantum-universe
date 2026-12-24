"""Review 88: replay, frozen targets, an exactly solvable model for both lemmas, and controls.

HOMOGENEOUS SU(2) Wilson action in four dimensions, 14/25 <= beta <= 13/20, periodic cubic slices of even side >= 4: PROOF
CANDIDATE. Targets were frozen in docs/REVIEW88-REPLAY-TARGETS.md before any program was imported. The Z2 checks
(targets P4 and P5) are independent of the imported programs. The checked homogeneous endpoint stays at beta <= 17/50.
"""
import hashlib
import itertools
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
BOX = ROOT / "review88"
BASE = (ROOT / "review82", ROOT / "review85")
TARGETS = ROOT / "docs" / "REVIEW88-REPLAY-TARGETS.md"
PINS = {
    BOX / "reach88.py": "7ccfb6a907e4824d901f9b87f3fd746ea0fb8db9ba24e14b871575896c3ea41b",
    BOX / "recon88.py": "b9ddd02fa96ce7a9a10468c6107a25159fa3f5e71f84be2a096a3b40e13d141d",
    BOX / "reach88.hbp": "5a515e78f28c8cecabb89a5b0da131db1f01072549250a08c4bd066a579779a1",
    BOX / "recon88.hbp": "4502ec4336774105f730ce14814f5b6d4d94156630dcef0835b9fa197e31b902",
    BASE[0] / "half82.py": "7b4750f1a0ef2ac806312c983690e0b820a1fec305c5a65d09fa6466059def2b",
    BASE[0] / "recon82.py": "5da1b3a7f1ec7af6287f9c2363c9f0b6502dfaf15b45b65b02ab9ccae49dc8b6",
    BASE[1] / "reach85.py": "1d9506765b86c583d94a24a1784a09e0c746d08158325ef326ebc6bc5b04448d",
    BASE[1] / "recon85.py": "9c398b7582f79a9891e86d7e28178c17e39e094debce50e4ab65bc00e3d1ce01",
}
LAUNCH = "import runpy, sys; sys.path[:0] = sys.argv[2:]; runpy.run_path(sys.argv[1], run_name='__main__')"


def run(script, optimize=False):
    """the programs import half82, reach85 or recon82, recon85 from review82/ and review85/"""
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + ["-c", LAUNCH, str(script)] + [str(b) for b in BASE]
    return subprocess.run(cmd, capture_output=True, timeout=900)


# ---- Z2 gauge theory on the 2x2x2 slice, plaquette weight q + p*sigma: every matrix element is an exact integer over q^24 ----
D = pow(10, 40)
WEIGHTS = ((1, 20), (4, 25), (1, 4))
SITES = tuple(itertools.product((0, 1), repeat=3))
LINKS = tuple((x, k) for x in SITES for k in range(3))
BIT = {link: 1 << i for i, link in enumerate(LINKS)}


def up(a, b):
    return -(-a // b)


def times(a, b):
    return up(a * b, D)


def step(x, k):
    return tuple(v ^ (i == k) for i, v in enumerate(x))


PLAQ = {}
for _x in SITES:
    for _a, _b in ((0, 1), (0, 2), (1, 2)):
        PLAQ[BIT[_x, _a] | BIT[step(_x, _a), _b] | BIT[step(_x, _b), _a] | BIT[_x, _b]] = (_a, _b, _x)
LINE = tuple(BIT[x, k] | BIT[step(x, k), k] for k in range(3) for x in SITES if x[k] == 0)


def parity(chain):
    """number of links crossing each direction, modulo 2"""
    return tuple(sum(1 for x in SITES if x[k] == 0 and chain & BIT[x, k]) % 2 for k in range(3))


def closed(masks):
    """all sums modulo 2 of the given chains"""
    out = {0}
    for m in masks:
        if m not in out:
            out |= {c ^ m for c in out}
    return out


CHAINS = closed(tuple(PLAQ) + LINE)
LOW = [c for c in CHAINS if bin(c).count("1") == 4]
NEUTRAL = [0] + sorted(c for c in LOW if parity(c) == (0, 0, 0))
KINKS = sorted(c for c in LOW if parity(c) == (1, 0, 0))
FACTORS = {c: [c] if c in PLAQ else [m for m in LINE if m & c == m] for c in NEUTRAL}


def means(p, q, plaquettes, twist=0):
    """{chain: sum over plaquette sets with this boundary of sign p^area q^(n-area)}, exact"""
    table = {0: 1}
    for m in plaquettes:
        a, b, x = PLAQ[m]
        s = -p if twist >> (a + b - 1) & 1 and x[a] == x[b] == 0 else p
        new = {}
        for r, v in table.items():
            new[r] = new.get(r, 0) + q * v
            new[r ^ m] = new.get(r ^ m, 0) + s * v
        table = new
    return table


def lemma_a(p, q):
    """<s|F|t> for the constant and the 42 neutral states of energy 4, and for 4 winding lines against lines and kinked loops, four twists"""
    flat = {(d, h): means(p, q, [m for m, (a, b, x) in PLAQ.items() if 3 - a - b == d and x[d] == h]) for d in range(3) for h in (0, 1)}
    norm = up((pow(q * q + p * p, 4) + pow(2 * p * q, 4)) * D, pow(q, 8))
    small = closed([m for m, (a, b, x) in PLAQ.items() if a + b == 1 and x[2] == 0] + [m for m in LINE if m & sum(BIT[x, k] for x in SITES if x[2] == 0 for k in (0, 1)) == m])
    k = sum(up(pow(p, bin(c).count("1")) * D, pow(q, bin(c).count("1"))) for c in small if c)
    t = [up(pow(p, n) * D, pow(q, n)) for n in range(8)]

    def bound(parts, rest=True):
        best = None
        for d in range(3):
            along = [m for m in parts if any(m & BIT[x, d] for x in SITES)]
            if len(along) > 1 or any(m not in PLAQ for m in along):
                continue
            half = [0, 0]
            for m in parts:
                if m not in along:
                    for (x, _), b in BIT.items():
                        half[x[d]] ^= m & b
            ch = [parity(h) for h in half]
            if ch[0] != ch[1]:
                return 0
            c = sum(ch[0])
            main = 0 if c else times(*(up(flat[d, h].get(half[h], 0) * D, pow(q, 4)) for h in (0, 1)))
            if along:
                v = times(t[1], main) + rest * times(norm, (t[1] + t[3] if c == 1 else t[3] + t[5]) + times(t[1], k))
            elif c:
                v = rest * times(norm, 2 * t[2 if c == 1 else 4] + times(t[2], k))
            else:
                v = main + rest * times(norm, 2 * t[4] + min(times(t[2], k), 4 * (t[4] + 2 * t[6]) + times(t[4], k)))
            best = v if best is None else min(best, v)
        return best

    lines = LINE[:4]
    pairs = [(s ^ u, sorted(set(FACTORS[s]) ^ set(FACTORS[u]))) for s, u in itertools.combinations(NEUTRAL, 2)]
    pairs += [(s ^ u, [s, u] if s != u else []) for s in lines for u in lines]
    rows = [(r, bound(f), bound(f, False)) for r, f in pairs]
    # a line and a kinked loop of the same plane differ by one plaquette; otherwise they lie on different slices, charged
    same = times(t[1] + t[3], D + t[4]) + times(norm, 2 * t[4] + times(t[2], k))
    other = times(norm, 2 * t[2] + times(t[2], k))
    for s in lines:
        for u in KINKS:
            v = same if s ^ u in PLAQ else other
            rows.append((s ^ u, v, v))
    count = above = only_main = 0
    for twist in (0, 1, 3, 7):
        exact = means(p, q, PLAQ, twist)
        for r, full, main in rows:
            e = abs(exact[r]) * D
            count += 1
            above += e > full * pow(q, 24)
            only_main += e > main * pow(q, 24) + pow(10, 10)
    return count, above, only_main


def cube_root(x):
    lo, hi = 0, 1 << (x.bit_length() + 1)
    while hi - lo > 1:
        c = (lo + hi) // 2
        lo, hi = (lo, c) if c * c * c >= x * D * D else (c, hi)
    return hi


def lemma_b(p, q):
    """diagonal kernel: neutral part, largest charged part, bound of one sector, bound of all sectors"""
    part = {}
    for c in CHAINS:
        e = bin(c).count("1")
        part[parity(c)] = part.get(parity(c), 0) + up(pow(p, e) * D, pow(q, e))
    # cosh(2 beta m) with exp(2 beta) = (q+p)/(q-p); the mean over sums of j signs of its cube
    a, b = q + p, q - p
    cosh = [up((pow(a, 2 * m) + pow(b, 2 * m)) * D, 2 * pow(a * b, m)) for m in range(4)]
    cube = [times(times(x, x), x) for x in cosh]
    h = [D, cube[1], up(cube[2] + D, 2), up(cube[3] + 3 * cube[1], 4)]
    h = [times(x, cube_root(x)) for x in h]
    scale, one = pow(q * q - p * p, 12), pow(q, 24)
    return (part[0, 0, 0], max(v for c, v in part.items() if any(c)), up((h[3] + 3 * h[2] + 3 * h[1] + h[0]) * scale, 8 * one), up(h[3] * scale, one))


class Review88Tests(unittest.TestCase):
    def test_bytes_targets_and_classification(self):
        text = TARGETS.read_text()
        self.assertIn("Post-exploration replication, not a prospective prediction", text)
        self.assertIn("Class: **PROOF CANDIDATE**", text)
        self.assertIn("stays at **β ≤ 17/50**", text)
        for path, digest in PINS.items():
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), digest, path.name)
            self.assertIn(digest, text, path.name)

    def test_replay_normal_and_optimized(self):
        for stem in ("reach88", "recon88"):
            for optimize in (False, True):
                with self.subTest(program=stem, optimize=optimize):
                    out = run(BOX / (stem + ".py"), optimize)
                    self.assertEqual(out.returncode, 0, out.stderr.decode())
                    self.assertEqual(out.stdout, (BOX / (stem + ".hbp")).read_bytes())

    def test_P1_P2_P3_values(self):
        lines = (BOX / "reach88.hbp").read_text().splitlines()
        cells = [x.split("|") for x in lines if x.startswith("CELL|")]
        ends = [[int(v.split("/")[0]) for v in c[1][len("beta=["):-1].split(",")] for c in cells]
        values = [int(c[9].split("<=")[1]) for c in cells]
        self.assertEqual(len(cells), 17)
        self.assertEqual((ends[0][0] * 25, ends[-1][1] * 20), (14 * 3200, 13 * 3200))
        self.assertEqual(2048 * 25, 16 * 3200)
        self.assertTrue(all(a[1] == b[0] for a, b in zip(ends, ends[1:])))
        for number, low, high, largest in ((359, 1792, 2048, 35188), (408, 2048, 2080, 41630)):
            part = [v for v, e in zip(values, ends) if low <= e[0] and e[1] <= high]
            self.assertEqual(max(part), largest)
            # 1 + x + x^2/2 at x = number/10000 is a lower bound of exp(x)
            self.assertLessEqual(largest * 200000000, 1000000 * (2 * number * 10000 + number * number))
        gaps = [x for x in lines if x.startswith("GAP|")]
        self.assertEqual(len(gaps), 2)
        self.assertIn("e(2)<=359/10000|lambda1/lambda0<=835/1000 on every cubic slice of side 2n, n>=2|single_steps_to_n=63", gaps[0])
        self.assertIn("e(2)<=408/10000|lambda1/lambda0<=91/100 on every cubic slice of side 2n, n>=2|single_steps_to_n=124", gaps[1])
        other = (BOX / "recon88.hbp").read_text()
        for piece in ("neutral=54|lines_per_direction=4|kinked_loops_per_direction=16|found_by=ENUMERATION",
                      "cover=[2240/4000,2560/4000]|largest_exp(e2)-1_1e9<=35392951|", "rate=835/1000,n=63|PASS",
                      "cover=[2560/4000,2600/4000]|largest_exp(e2)-1_1e9<=41364158|", "rate=91/100,n=124|PASS"):
            self.assertIn(piece, other)

    def test_P4_P5_exact_model(self):
        for p, q in WEIGHTS:
            with self.subTest(p=p, q=q):
                elements, above, only_main = lemma_a(p, q)
                self.assertEqual((elements, above), (4 * 903 + 4 * 80, 0))
                self.assertGreater(only_main, 0)  # control: without its remainder the bound fails
                neutral, charged, bound, whole = lemma_b(p, q)
                self.assertLessEqual(neutral, bound)
                self.assertLessEqual(charged, bound)
                self.assertLess(bound, whole)

    def test_N1_negative_controls(self):
        cases = (
            ("reach88.py", (("(408, 91, 100,", "(407, 91, 100,"),), "ArithmeticError: cell"),
            ("reach88.py", (("(408, 91, 100,", "(408, 87, 100,"),), "ArithmeticError: rate at n = 99"),
            ("reach88.py", (("[1792, 1870,", "[1800, 1870,"),), "ArithmeticError: cover"),
            ("reach88.py", (("min(mul(u8, low), 492*mul(u8, m))", "492*mul(u8, m)"),), "ArithmeticError: cell"),
            ("reach88.py", (("k0, ke = min(full, free-S), min(full, free)", "k0, ke = full, full"),), "ArithmeticError: cell"),
            ("reach88.py", (("2*mul(u6, lk)", "32*mul(u6, m)"),), "ArithmeticError: cell"),
            ("reach88.py", (("min(mul(self.u2, self.k, norm), mul(self.u4+2*self.u6, root_up(mul(*low)))+mul(self.u4, self.k, norm))",
                             "mul(self.u2, self.k, norm)"),), "ArithmeticError: cell"),
            ("recon88.py", (("[True, 54, 16]", "[True, 54, 15]"),), "ArithmeticError: states"),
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
