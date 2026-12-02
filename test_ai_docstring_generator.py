import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import ai_docstring_generator as m
class T(unittest.TestCase):
    def test_inserts(self):
        updated = m.add_docstrings("def score_rows():\n    return 1\n")
        self.assertIn("Score rows.", updated)
    def test_keeps_existing(self):
        source = 'def score_rows():\n    """Keep me."""\n    return 1\n'
        self.assertEqual(m.add_docstrings(source).count("Keep me."), 1)
        self.assertNotIn("Score rows.", m.add_docstrings(source))
    def test_no_function(self):
        with self.assertRaises(ValueError):
            m.add_docstrings("x = 1\n")
