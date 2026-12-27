import unittest

from desk import search


class SearchTests(unittest.TestCase):
    def test_punctuation_and_case(self):
        self.assertEqual(search("RETURN label?", 2), "returns")

    def test_repeated_words(self):
        self.assertIsNone(search("locker locker", 2))

    def test_tie(self):
        self.assertIsNone(search("locker address"))

    def test_empty_query(self):
        self.assertIsNone(search(""))

    def test_unsupported_request(self):
        self.assertIsNone(search("Can I delete my account?", 2))

    def test_threshold_tradeoff(self):
        self.assertEqual(search("When does my locker PIN expire?", 1), "locker")
        self.assertIsNone(search("When does my locker PIN expire?", 2))
