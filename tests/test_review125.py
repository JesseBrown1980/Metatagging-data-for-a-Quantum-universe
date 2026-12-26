"""Review 125: replay of the independent re-derivation of Reviews 82 and 85's analytic core.

J1.  The 2^3 census rebuilt from the lattice: 24 plaquettes, 12 winding lines, 18 PARALLEL pairs splitting
12 neighbours and 6 diagonal, giving 24*4 + 18*16 + 12*9 = 492.  The 48 cross-direction pairs are excluded
because the centre acts by (-1)^label, so they carry charge in both directions.  The 2^2 slice gives 10
states summing to 84.

J2.  The exponent chain rebuilt from the recursion: four Rayleigh steps give 4, 16, 64, 256.

J3.  The normalisation rebuilt plaquette by plaquette: 24, 6, 20, 64, 192, with
256*24 - 256*6 - 64*20 - 16*64 - 4*192 = 1536, the plaquette count of the 4^4 torus.

J4.  The crossing-pair bound rebuilt from the quaternions: 16(a0^2 b0^2 + (a.b)^2/3), bilinear after
Cauchy-Schwarz, maximum at a corner, bound 16.

J5.  THE STANDING EXPOSURE IS NOT DISCHARGED.  The charged-state censuses of Review 85 section 3 are not
verified here, the numeric chain is not re-run, the margin map is a measurement and not certified by the
program, and THREE AI READINGS ARE NOT A HUMAN READING.
"""
import hashlib
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
BOX = ROOT / "review125"
TARGETS = ROOT / "docs" / "REVIEW125-REPLAY-TARGETS.md"
PINS = {
    BOX / "core125.py": "d63f3de13fd417e96e995e8d525fb458f7bdb21679b7817cea49cfe7c8ba9f8e",
    BOX / "core125.hbp": "6e9b899306135c18fbdd18898699defc2c484d1825908b32d6490ecb1a4ddb3e",
}


def run(script, optimize=False):
    cmd = [sys.executable, "-I", "-B"] + (["-O"] if optimize else []) + [str(script)]
    return subprocess.run(cmd, capture_output=True, timeout=2400)


class Review125Tests(unittest.TestCase):
    def test_bytes_targets_and_classification(self):
        text = TARGETS.read_text()
        for piece in ['**INDEPENDENT RE-DERIVATION OF AN ANALYTIC CORE, PLUS A MARGIN MAP**', 'the standing exposure is NOT discharged, because three AI readings are not a human reading', 'the charged-state censuses of Review 85 §3 are not independently verified here', "the margin map is a measurement made by replaying the repository's own scripts", 'It does not advance the open question', 'No division operator and no rational-number library', 'The exposure is not a property of the result; it is a property of the last cell', 'sits in a cell with about twenty per cent of slack']:
            self.assertIn(piece, text)
        for path, digest in PINS.items():
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), digest, path.name)
            self.assertIn(digest, text, path.name)

    def test_replay_normal_and_optimized(self):
        for optimize in (False, True):
            with self.subTest(optimize=optimize):
                out = run(BOX / "core125.py", optimize)
                self.assertEqual(out.returncode, 0, out.stderr.decode())
                self.assertEqual(out.stdout, (BOX / "core125.hbp").read_bytes())

    def test_receipt_values(self):
        text = (BOX / "core125.hbp").read_text()
        lines = text.splitlines()
        self.assertEqual(len(lines), 29)
        for piece in ['J1|slice=2^3|plaquettes=24|winding_lines=12|lines_per_direction=4|parallel_pairs=18|neighbours=12|diagonal=6|cross_direction_pairs_EXCLUDED=48', 'J1|sum_of_suprema_at_level_four=24*4+18*16+12*9=492|review_82_constant=492|AGREE=YES', 'J1|slice=2^2|plaquettes=4|winding_lines=4|parallel_pairs=2|states=10|sum_of_suprema=84|review_85_constant=84|AGREE=YES', 'J2|rayleigh_steps=4|exponent_after_each=4,16,64,256|review_85_chain=4,16,64,256|AGREE=YES', 'J3|box=R_ring_2free_2free_4|plaquettes=20|review_85_value=20|AGREE=YES', 'J3|alternating_sum=256*24-256*6-64*20-16*64-4*192=1536|plaquettes_of_the_4^4_torus=1536|NORMALISING_FACTORS_CANCEL=YES', 'J4|sum_of_squares=16(a0^2b0^2+(a.b)^2/3)|after_cauchy_schwarz=BILINEAR_IN_a0^2_AND_b0^2|corner_values_x3=1,0,0,3|maximum_x3=3|bound=16|review_85_bound=16|AGREE=YES', 'J5|charged_state_censuses_of_review_85_section_3=NOT_INDEPENDENTLY_VERIFIED', 'J5|standing_exposure_discharged=NO|reason=THREE_AI_READINGS_ARE_NOT_A_HUMAN_READING', 'REVIEW125|controls=8|all_rejected=YES']:
            self.assertIn(piece, text)
        self.assertEqual(lines[-1], 'REVIEW125|census=AGREES|exponents=AGREE|normalisation=CANCELS|crossing_bound=AGREES|standing_exposure=NOT_DISCHARGED|theorems_moved=NONE')

    def test_negative_controls(self):
        cases = [('EXPECTED_492 = 492', 'EXPECTED_492 = 500', 'ArithmeticError: the level-four supremum sum is not 492'), ('EXPECTED_84 = 84', 'EXPECTED_84 = 80', 'ArithmeticError: the 2^2 level-four supremum sum is not 84'), ('need(crossing == 48', 'need(crossing == 24', 'ArithmeticError: the cross-direction pair count is not 48'), ('faces *= n if per else n - 1', 'faces *= n', 'ArithmeticError: the plaquette count of H_hypercube_2free^4 is not 24'), ('TORUS_4D_PLAQUETTES = 1536', 'TORUS_4D_PLAQUETTES = 1535', 'ArithmeticError: the normalising factors do not cancel'), ('return label % 2', 'return (label + 1) % 2', 'ArithmeticError: the centre action is misread'), ('need(corners == [1, 0, 0, 3]', 'need(corners == [1, 0, 0, 4]', 'ArithmeticError: the corner values are not as derived'), ('        e *= 4\n', '        e *= 3\n', 'ArithmeticError: the exponent chain is not 4, 16, 64, 256')]
        source = (BOX / "core125.py").read_text()
        rejected = 0
        for old, new, expected in cases:
            with self.subTest(mutation=old[:40]):
                self.assertEqual(source.count(old), 1, old[:40])
                with tempfile.TemporaryDirectory() as tmp:
                    bad = pathlib.Path(tmp) / "core125.py"
                    bad.write_text(source.replace(old, new))
                    out = run(bad)
                    self.assertNotEqual(out.returncode, 0, old[:40])
                    self.assertIn(expected, out.stderr.decode(), old[:40])
                    rejected += 1
        with tempfile.TemporaryDirectory() as tmp:
            bad = pathlib.Path(tmp) / "core125.hbp"
            bad.write_bytes((BOX / "core125.hbp").read_bytes().replace(b'=492|review_82_constant=492', b'=493|review_82_constant=492'))
            self.assertNotEqual(hashlib.sha256(bad.read_bytes()).hexdigest(),
                                PINS[BOX / "core125.hbp"])
            rejected += 1
        self.assertEqual(rejected, 9)
        print("R125_REPLAY|tamper_controls=%d_REJECTED|json=0" % rejected)


if __name__ == "__main__":
    unittest.main()
