"""Metatag v3: the eleven experiments, the outside reader, forgeries and damaged engines."""
import subprocess
import sys
import unittest
from pathlib import Path

HOME = Path(__file__).resolve().parents[1]/'metatag_v3'


class MetatagV3(unittest.TestCase):
    def test_all(self):
        r = subprocess.run([sys.executable, '-B', '-X', 'utf8', str(HOME/'test_v3.py')], capture_output=True, text=True, encoding='utf-8')
        self.assertEqual(r.returncode, 0, r.stdout+r.stderr)
        self.assertIn('TEST|checks=31|passed=31', r.stdout)


if __name__ == '__main__':
    unittest.main()
