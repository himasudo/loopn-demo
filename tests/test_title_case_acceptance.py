import sys
import unittest

sys.path.insert(0, "src")
import strings


class TitleCaseAcceptanceTests(unittest.TestCase):
    def test_uppercases_each_word_start_and_lowercases_the_rest(self):
        self.assertEqual(strings.title_case("pYTHON aPI"), "Python Api")
        self.assertEqual(strings.title_case("mIXed CASE, 42ND"), "Mixed Case, 42nd")
        self.assertEqual(strings.title_case("éCOLE déjà"), "École Déjà")

    def test_preserves_spaces_and_empty_input(self):
        self.assertEqual(strings.title_case("  fOO   bAR "), "  Foo   Bar ")
        self.assertEqual(strings.title_case(""), "")

    def test_splits_only_on_space_character(self):
        self.assertEqual(strings.title_case("a\tb c\nd"), "A\tb C\nd")

    def test_existing_shout_behavior(self):
        self.assertEqual(strings.shout("quiet"), "QUIET!")


if __name__ == "__main__":
    unittest.main()
