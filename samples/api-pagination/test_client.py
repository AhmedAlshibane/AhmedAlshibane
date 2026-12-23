import unittest
from client import collect

class ClientTests(unittest.TestCase):
    def test_two_pages(self):
        pages = {None: {"items": [1], "next_cursor": "a"}, "a": {"items": [2]}}
        self.assertEqual(collect(pages.__getitem__), [1, 2])
    def test_cycle(self):
        with self.assertRaises(ValueError):
            collect(lambda _: {"items": [], "next_cursor": "a"})
    def test_limit(self):
        with self.assertRaises(ValueError):
            collect(lambda _: {"items": [], "next_cursor": "a"}, 1)
    def test_invalid_items(self):
        with self.assertRaises(ValueError):
            collect(lambda _: {"items": "invalid"})
