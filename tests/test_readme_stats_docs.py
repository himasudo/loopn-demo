import pathlib
import re
import unittest


class StatsReadmeDocumentationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.readme = pathlib.Path(__file__).resolve().parents[1].joinpath("README.md").read_text().lower()
        cls.words = set(re.findall(r"[a-z]+", cls.readme))

    def test_documents_function_names_and_parameter(self):
        for name in ("mean", "median", "values"):
            with self.subTest(name=name):
                self.assertIn(name, self.words)

    def test_documents_empty_input_exception(self):
        self.assertIn("valueerror", self.words)
        self.assertIn("empty", self.words)

    def test_documents_even_length_median_averaging_rule(self):
        self.assertIn("even", self.words)
        self.assertIn("average", self.words)
        self.assertIn("middle", self.words)


if __name__ == "__main__":
    unittest.main()
