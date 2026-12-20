import unittest

from app import merge, run


class T(unittest.TestCase):
    def test_merge(self):
        self.assertEqual(merge({"a": 1}, {"b": 2}), {"a": 1, "b": 2})

    def test_run(self):
        self.assertEqual(run(lambda: 3), 3)


if __name__ == "__main__":
    unittest.main()
