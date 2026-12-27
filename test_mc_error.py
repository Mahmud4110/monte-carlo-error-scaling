import io
import unittest

from mc_error import fit, load_runs


class ScalingTests(unittest.TestCase):
    def parse(self, rows):
        return load_runs(io.StringIO("histories,relative_error\n" + rows))

    def test_inverse_square_root(self):
        slope, score = fit(self.parse("400,.05\n100,.1\n1600,.025"))
        self.assertAlmostEqual(slope, -0.5)
        self.assertAlmostEqual(score, 1)

    def test_plateau(self):
        slope, score = fit(self.parse("10,.2\n20,.2\n50,.2"))
        self.assertAlmostEqual(slope, 0)
        self.assertIsNone(score)

    def test_two_distinct_counts(self):
        with self.assertRaises(ValueError):
            self.parse("10,.1\n10,.11\n40,.05")

    def test_bad_values(self):
        for row in ("-3,.1", "3,0", "3,nan", "3,inf", "3,", "3,.3,4"):
            with self.subTest(row=row), self.assertRaisesRegex(ValueError, "line 5"):
                self.parse("10,.1\n20,.08\n40,.05\n" + row)

    def test_wrong_header(self):
        with self.assertRaisesRegex(ValueError, "header"):
            load_runs(io.StringIO("n,e\n"))
