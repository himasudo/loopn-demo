import pathlib
import re
import sys
import unittest

sys.path.insert(0, "src")
import stats


class ModeAcceptanceTests(unittest.TestCase):
    def test_most_common_value_and_tie_breaking(self):
        self.assertEqual(stats.mode([8, 4, 8, 4, 4, 8, 2]), 4)
        self.assertEqual(stats.mode([9, -3, 9, -3]), -3)
        self.assertEqual(stats.mode([6, 1, 6, 1, 2, 2]), 1)

    def test_singleton_and_float_values(self):
        self.assertEqual(stats.mode([-11]), -11)
        self.assertEqual(stats.mode([3.75, -2.0, 3.75]), 3.75)

    def test_does_not_mutate_input(self):
        values = [7, 2, 7, 5, 2, 7]
        original = values[:]
        self.assertEqual(stats.mode(values), 7)
        self.assertEqual(values, original)

    def test_empty_input_raises_value_error(self):
        with self.assertRaises(ValueError):
            stats.mode([])

    def test_readme_mentions_mode_interface_and_exception(self):
        readme = pathlib.Path(__file__).resolve().parents[1].joinpath("README.md").read_text().lower()
        words = set(re.findall(r"[a-z]+", readme))
        for name in ("mode", "values", "valueerror"):
            with self.subTest(name=name):
                self.assertIn(name, words)


if __name__ == "__main__":
    unittest.main()
