import sys
import unittest

sys.path.insert(0, "src")
import stats


class StatsAcceptanceTests(unittest.TestCase):
    def test_mean_varied_values(self):
        self.assertEqual(stats.mean([3, 8, -2, 7]), 4)
        self.assertEqual(stats.mean([-4.5, 1.5, 2.0]), -1 / 3)
        self.assertEqual(stats.mean([11]), 11)

    def test_mean_empty_raises(self):
        with self.assertRaises(ValueError):
            stats.mean([])

    def test_median_odd_length_and_unsorted_input(self):
        self.assertEqual(stats.median([12, -3, 5, 1, 9]), 5)
        self.assertEqual(stats.median([6]), 6)

    def test_median_even_length_averages_middle_values(self):
        self.assertEqual(stats.median([14, -2, 8, 4]), 6)
        self.assertEqual(stats.median([1.5, -3.5, 7.0, 2.0, 8.5, -1.0]), 1.75)

    def test_median_empty_raises(self):
        with self.assertRaises(ValueError):
            stats.median([])


if __name__ == "__main__":
    unittest.main()
