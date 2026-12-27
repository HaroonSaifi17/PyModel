import unittest

from recommendations import top_matches


class RecommendationsTest(unittest.TestCase):
    def test_excludes_selected_even_when_tied(self):
        self.assertEqual(top_matches([1, 1, 0.5], 1), [0, 2])

    def test_short_and_long_catalogs(self):
        self.assertEqual(top_matches([1], 0), [])
        self.assertEqual(top_matches(range(8), 7), [6, 5, 4, 3, 2])
