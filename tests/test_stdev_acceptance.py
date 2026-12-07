import pathlib
import sys
import unittest

sys.path.insert(0, "src")
import stats


class StdevAcceptanceTests(unittest.TestCase):
    def test_population_standard_deviation_for_varied_inputs(self):
        self.assertAlmostEqual(stats.stdev([3, 3, 7, 11]), 3.3166247903554, places=12)
        self.assertAlmostEqual(stats.stdev([-5, -1, 3]), 3.265986323710904, places=12)
        self.assertAlmostEqual(stats.stdev([0.25, 1.75, 4.25]), 1.6499158227686108, places=12)
        self.assertAlmostEqual(stats.stdev([2, 3, 8, 13, 19]), 6.356099432828281, places=12)

    def test_singleton_and_constant_values_have_zero_deviation(self):
        self.assertEqual(stats.stdev([42]), 0.0)
        self.assertEqual(stats.stdev([-8, -8, -8, -8]), 0.0)

    def test_does_not_mutate_input(self):
        values = [9, -2, 4, 4, 17]
        original = values[:]
        stats.stdev(values)
        self.assertEqual(values, original)

    def test_empty_input_raises_value_error(self):
        with self.assertRaises(ValueError):
            stats.stdev([])

    def test_readme_documents_stdev_section_and_required_names(self):
        readme = pathlib.Path(__file__).resolve().parents[1].joinpath("README.md").read_text()
        heading = "### `stdev(values)`"
        self.assertIn(heading, readme)
        section = readme.split(heading, 1)[1].split("\n### ", 1)[0]
        for name in ("stdev", "values", "ValueError"):
            with self.subTest(name=name):
                self.assertIn(name.lower(), section.lower())


if __name__ == "__main__":
    unittest.main()
